//+------------------------------------------------------------------+
//| SinyalMT5.mq5                                                     |
//| Versi UPSTASH: mengirim candle XAUUSD, NAS100, dan BTCUSD dari     |
//| broker kamu ke antrean Redis (Upstash) setiap kali candle M1 tutup.|
//| Antrean dibaca worker.py di GitHub Actions (tanpa server).         |
//|                                                                   |
//| EA ini TIDAK membuka, menutup, atau mengubah order apa pun.       |
//| Ia hanya membaca harga dan mengirimnya lewat internet.            |
//+------------------------------------------------------------------+
#property copyright "Aplikasi sinyal pribadi"
#property version   "2.02"
#property description "Kirim candle broker (M1-H1) ke antrean Upstash tiap menit. Tidak melakukan trading."

input string UpstashUrl   = "";    // Alamat REST Upstash, contoh https://xxxx.upstash.io (tanpa / di akhir)
input string UpstashToken = "";    // Token REST Upstash yang BISA MENULIS (bukan read-only)
input string Kunci     = "";       // Kunci: isi dengan CRON_SECRET (sama dengan di GitHub Secrets)
input string NamaAntrean = "sinyal:mt5q"; // Harus sama dengan QUEUE_KEY di worker (biarkan bawaan)
input string SimbolXAU = "XAUUSDc"; // Nama simbol emas di Market Watch (kosongkan bila tidak dipakai)
input string SimbolNAS = "USTECc"; // Nama simbol NAS100 di Market Watch (kosongkan bila tidak dipakai)
input string SimbolBTC = "BTCUSDc"; // Nama simbol Bitcoin di Market Watch (kosongkan bila tidak dipakai)
input int    JumlahBar = 800;      // Jumlah candle per timeframe (minimal 150). Jaga di bawah 900 agar muat batas 1 MB Upstash gratis

#define NSYM 3
string          KEYS[NSYM] = {"XAUUSD", "NASDAQ", "BTCUSD"};    // nama instrumen di aplikasi
string          SYMS[NSYM];                           // nama simbol di broker
ENUM_TIMEFRAMES TFS[4]  = {PERIOD_M5, PERIOD_M15, PERIOD_M30, PERIOD_H1};
string          TFN[4]  = {"M5", "M15", "M30", "H1"};
datetime        sentClosed[NSYM][4];                  // candle tertutup terakhir yang sudah terkirim
datetime        lastMinute = 0;
datetime        lastTry    = 0;
int             okCount    = 0;
string          lastStatus = "menunggu candle M1 berikutnya";
string          baseUrl;
string          token;

//+------------------------------------------------------------------+
//| Bersihkan hasil tempel: spasi, baris baru, kutip, "NAMA=" di depan |
//+------------------------------------------------------------------+
string Bersih(string v)
  {
   StringReplace(v, "\r", "");
   StringReplace(v, "\n", "");
   StringReplace(v, "\t", "");
   StringReplace(v, "\"", "");
   StringReplace(v, "'", "");
   StringTrimLeft(v);
   StringTrimRight(v);
   if(StringFind(v, "UPSTASH_") == 0 || StringFind(v, "KV_") == 0)
     {
      int p = StringFind(v, "=");
      if(p >= 0)
         v = StringSubstr(v, p + 1);
      StringTrimLeft(v);
     }
   return(v);
  }

//+------------------------------------------------------------------+
int OnInit()
  {
   SYMS[0] = SimbolXAU;
   SYMS[1] = SimbolNAS;
   SYMS[2] = SimbolBTC;
   baseUrl = Bersih(UpstashUrl);
   token   = Bersih(UpstashToken);
   if(StringFind(baseUrl, "https://") == 0)
     {
      int garis = StringFind(baseUrl, "/", 8);               // buang path setelah nama domain
      if(garis > 0)
         baseUrl = StringSubstr(baseUrl, 0, garis);
     }

   if(StringLen(Kunci) == 0)
     {
      Alert("SinyalMT5: isi input 'Kunci' dengan CRON_SECRET.");
      return(INIT_PARAMETERS_INCORRECT);
     }
   if(StringLen(baseUrl) == 0 || StringLen(token) == 0)
     {
      Alert("SinyalMT5: isi input 'UpstashUrl' dan 'UpstashToken' (dari dashboard Upstash > REST API).");
      return(INIT_PARAMETERS_INCORRECT);
     }
   if(StringFind(baseUrl, "https://") != 0 || StringFind(baseUrl, ".upstash.io") < 0)
     {
      Alert("SinyalMT5: UpstashUrl salah. Harus https://....upstash.io (bagian REST API), terbaca: " + baseUrl);
      return(INIT_PARAMETERS_INCORRECT);
     }
   Print("SinyalMT5: alamat yang WAJIB ada di daftar Allow WebRequest: ", baseUrl);
   for(int s = 0; s < NSYM; s++)
     {
      if(SYMS[s] == "")
         continue;
      if(!SymbolSelect(SYMS[s], true))
        {
         Alert("SinyalMT5: simbol '" + SYMS[s] + "' tidak ditemukan. Salin nama persis dari Market Watch.");
         return(INIT_PARAMETERS_INCORRECT);
        }
     }
   for(int s = 0; s < NSYM; s++)
      for(int k = 0; k < 4; k++)
         sentClosed[s][k] = 0;
   EventSetTimer(5);
   Show();
   return(INIT_SUCCEEDED);
  }

//+------------------------------------------------------------------+
void OnDeinit(const int reason)
  {
   EventKillTimer();
   Comment("");
  }

//+------------------------------------------------------------------+
void OnTick() { }

//+------------------------------------------------------------------+
//| Selisih jam server broker terhadap UTC (detik), dibulatkan 15 mnt |
//+------------------------------------------------------------------+
int ServerOffset()
  {
   double d = (double)(TimeTradeServer() - TimeGMT());
   return((int)(MathRound(d / 900.0) * 900.0));
  }

//+------------------------------------------------------------------+
//| Tambahkan candle ke JSON. Kembalikan jumlah candle.               |
//+------------------------------------------------------------------+
int AppendRates(string &js, const string sym, const ENUM_TIMEFRAMES tf, const int count, const int off)
  {
   MqlRates r[];
   ArraySetAsSeries(r, false);                    // urut dari lama ke baru
   int n = CopyRates(sym, tf, 0, count, r);       // termasuk candle yang sedang berjalan
   if(n <= 0)
     {
      js += "[]";
      return(0);
     }
   int dg = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   js += "[";
   for(int i = 0; i < n; i++)
     {
      if(i > 0)
         js += ",";
      js += "[" + IntegerToString((long)r[i].time - off) + "," +
            DoubleToString(r[i].open, dg) + "," + DoubleToString(r[i].high, dg) + "," +
            DoubleToString(r[i].low, dg) + "," + DoubleToString(r[i].close, dg) + "]";
     }
   js += "]";
   return(n);
  }

//+------------------------------------------------------------------+
bool Push()
  {
   int off  = ServerOffset();
   int bars = (int)MathMax(JumlahBar, 150);
   datetime closedNow[NSYM][4];
   int      gotBars[NSYM][4];
   for(int s = 0; s < NSYM; s++)
      for(int k = 0; k < 4; k++)
        {
         closedNow[s][k] = 0;
         gotBars[s][k]   = 0;
        }

   string js = "{\"key\":\"" + Kunci + "\",\"sent\":" + IntegerToString((long)TimeGMT()) +
               ",\"server_offset\":" + IntegerToString(off) + ",\"symbols\":{";
   int ns = 0;
   for(int s = 0; s < NSYM; s++)
     {
      if(SYMS[s] == "")
         continue;
      if(ns > 0)
         js += ",";
      ns++;
      js += "\"" + KEYS[s] + "\":{\"broker\":\"" + SYMS[s] + "\",\"tf\":{\"M1\":";
      AppendRates(js, SYMS[s], PERIOD_M1, 150, off);
      for(int k = 0; k < 4; k++)
        {
         closedNow[s][k] = iTime(SYMS[s], TFS[k], 1);          // candle tertutup terakhir
         if(closedNow[s][k] != 0 && closedNow[s][k] != sentClosed[s][k])
           {
            js += ",\"" + TFN[k] + "\":";
            gotBars[s][k] = AppendRates(js, SYMS[s], TFS[k], bars, off);
           }
        }
      js += "}}";
     }
   js += "}}";

   char body[], res[];
   string resHeaders;
   int len = StringToCharArray(js, body, 0, WHOLE_ARRAY, CP_UTF8);
   if(len > 0)
      ArrayResize(body, len - 1);                              // buang karakter nol di akhir
   ResetLastError();
   string hdr = "Authorization: Bearer " + token + "\r\nContent-Type: text/plain\r\n";
   int code = WebRequest("POST", baseUrl + "/lpush/" + NamaAntrean, hdr, 20000, body, res, resHeaders);
   string txt = CharArrayToString(res, 0, WHOLE_ARRAY, CP_UTF8);

   if(code == -1)
     {
      int err = GetLastError();
      if(err == 4014 || err == 4006)
         lastStatus = "DITOLAK MT5 (error " + IntegerToString(err) + "). Tools > Options > Expert Advisors, centang 'Allow WebRequest', tambahkan persis: " + baseUrl;
      else
         lastStatus = "gagal kirim (error " + IntegerToString(err) + "), dicoba lagi otomatis";
      Print("SinyalMT5: ", lastStatus);
      return(false);
     }
   if(code != 200)
     {
      lastStatus = "Upstash menjawab HTTP " + IntegerToString(code) + ": " + StringSubstr(txt, 0, 160);
      Print("SinyalMT5: ", lastStatus);
      return(false);
     }
   if(StringFind(txt, "\"result\"") < 0)
     {
      lastStatus = "Upstash menolak: " + StringSubstr(txt, 0, 160);
      Print("SinyalMT5: ", lastStatus);
      return(false);
     }
   if(okCount % 10 == 0)                                        // batasi antrean (maks 120 kiriman) bila worker mati lama
     {
      char b2[], r2[];
      string h2;
      ArrayResize(b2, 0);
      WebRequest("POST", baseUrl + "/ltrim/" + NamaAntrean + "/0/119", hdr, 10000, b2, r2, h2);
     }
   for(int s = 0; s < NSYM; s++)
      for(int k = 0; k < 4; k++)
         if(gotBars[s][k] >= 130)                               // riwayat cukup: tandai terkirim
            sentClosed[s][k] = closedNow[s][k];
   okCount++;
   lastStatus = "OK " + TimeToString(TimeLocal(), TIME_MINUTES) + " (" + IntegerToString(okCount) + " kiriman) " +
                StringSubstr(txt, 0, 160);
   return(true);
  }

//+------------------------------------------------------------------+
void OnTimer()
  {
   datetime m = 0;
   for(int s = 0; s < NSYM; s++)
      if(SYMS[s] != "")
        {
         datetime t = iTime(SYMS[s], PERIOD_M1, 0);
         if(t > m)
            m = t;
        }
   if(m == 0 || m == lastMinute)
      return;                                                   // belum ada candle M1 baru
   if(TimeLocal() - lastTry < 20)
      return;                                                   // jeda setelah gagal
   lastTry = TimeLocal();
   if(Push())
      lastMinute = m;
   Show();
  }

//+------------------------------------------------------------------+
void Show()
  {
   int off = ServerOffset();
   Comment("SinyalMT5 -> Upstash " + baseUrl +
           "\nSimbol: " + (SYMS[0] == "" ? "-" : SYMS[0]) + " | " + (SYMS[1] == "" ? "-" : SYMS[1]) +
           " | " + (SYMS[2] == "" ? "-" : SYMS[2]) +
           "\nJam server broker: UTC" + (off >= 0 ? "+" : "") + DoubleToString(off / 3600.0, 1) +
           "\nStatus: " + lastStatus);
  }
//+------------------------------------------------------------------+
