"""Halaman dasbor (otomatis dari index.html). Disematkan agar ikut ter-bundle di hosting serverless."""
HTML = r'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b0e1a">
<title>Sinyal XAUUSD, NASDAQ & BTCUSD</title>
<style>
:root{
  --bg:#0b0e1a; --panel:#12162a; --line:#232a47; --text:#eef0f8; --mute:#8b93b3;
  --buy:#4ade80; --sell:#f87171; --wait:#fbbf24; --accent:#e8845f;
  --font:"Inter","Segoe UI",system-ui,-apple-system,Roboto,sans-serif;
}
*{box-sizing:border-box;margin:0}
body{background:var(--bg);color:var(--text);font-family:var(--font);
  padding:max(16px,env(safe-area-inset-top)) 16px max(24px,env(safe-area-inset-bottom));
  display:flex;justify-content:center;
  background-image:radial-gradient(900px 400px at 85% -10%,#2a1a2e55,transparent),
                   radial-gradient(700px 400px at 0% 100%,#16225255,transparent)}
main{width:100%;max-width:460px;display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
main>*{min-width:0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px}
.top{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
h1{font-size:22px;font-weight:700;letter-spacing:.2px}
.sub{color:var(--mute);font-size:13px;margin-top:4px}
.badge{font-weight:700;font-size:14px;padding:6px 14px;border-radius:8px;border:1.5px solid currentColor}
.BUY{color:var(--buy)} .SELL{color:var(--sell)} .WAIT{color:var(--wait)}
.price{font-size:30px;font-weight:700;margin-top:10px;font-variant-numeric:tabular-nums}
.chart{margin-top:10px}
svg{width:100%;height:auto;display:block}
.legend{display:flex;gap:14px;font-size:12px;color:var(--mute);justify-content:center;margin-top:6px;flex-wrap:wrap}
.legend i{display:inline-block;width:14px;height:2px;vertical-align:middle;margin-right:5px}
.grid{display:grid;grid-template-columns:1fr 1fr;border:1px solid var(--line);border-radius:10px;overflow:hidden}
.cell{padding:12px 14px;border-bottom:1px solid var(--line)}
.cell:nth-child(odd){border-right:1px solid var(--line)}
.cell:nth-last-child(-n+2){border-bottom:0}
.cell small{display:block;color:var(--mute);font-size:12px;margin-bottom:4px}
.cell b{font-size:18px;font-variant-numeric:tabular-nums}
.tp{color:var(--buy)} .sl{color:var(--sell)}
.bar{height:6px;background:var(--line);border-radius:4px;overflow:hidden;margin:8px 0 6px}
.bar>div{height:100%;background:var(--accent);border-radius:4px;transition:width .6s}
.row{display:flex;justify-content:space-between;font-size:13px}
.note{color:var(--mute);font-size:12px;line-height:1.5}
h2{font-size:15px;margin-bottom:8px}
.summary{font-size:14px;line-height:1.65;color:#d6daee}
.warn{margin-top:8px;font-size:13px;color:var(--wait)}
.ind{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.ind div{font-size:12px;color:var(--mute)} .ind b{display:block;color:var(--text);font-size:15px;margin-top:2px}
.status{font-size:12px;color:var(--mute);display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--buy);margin-right:6px}
.dot.stale{background:var(--wait)} .dot.err{background:var(--sell)}
.error{border-color:#6b2a2a;background:#2a1417;color:#fecaca;font-size:13px;line-height:1.5}
.hist{width:100%;border-collapse:collapse;font-size:12.5px;font-variant-numeric:tabular-nums}
.hist td,.hist th{padding:6px 4px;border-bottom:1px solid var(--line);text-align:left}
.hist th{color:var(--mute);font-weight:500}
.stick{position:sticky;top:0;z-index:20;display:grid;gap:14px;
  margin:calc(-1 * max(16px,env(safe-area-inset-top))) -16px -6px;
  padding:max(16px,env(safe-area-inset-top)) 16px 6px;
  background:rgba(11,14,26,.94);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.tabs{display:flex;gap:8px}
.tab{flex:1;background:var(--panel);color:var(--mute);border:1px solid var(--line);border-radius:10px;padding:11px 8px;font:600 14px var(--font);cursor:pointer}
.tab[aria-selected="true"]{color:var(--text);border-color:var(--accent);background:#1a1d33}
.note-box{margin-top:10px;font-size:12.5px;line-height:1.5;color:var(--wait);border:1px solid #5b4a1a;background:#2a2412;border-radius:8px;padding:8px 10px}
.note-box.fib-live{color:var(--buy);border-color:#1f6b3a;background:#0f2a1a}.note-box.fib-live.inzone{border:2px solid var(--buy);background:#123420}.fib-live .note-box{color:var(--buy);border-color:#1f6b3a;background:#12331f}
.CLOSED{color:var(--mute)}
.brow{display:flex;gap:8px;margin:8px 0}
.brow input{flex:1;min-width:0;background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:8px;padding:11px 12px;font:600 16px var(--font)}
.brow button{background:var(--panel);color:var(--mute);border:1px solid var(--line);border-radius:8px;padding:0 14px;font:600 14px var(--font);cursor:pointer}
.bgrid{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.bgrid div{background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:9px 11px}
.bgrid small{display:block;color:var(--mute);font-size:11.5px;margin-bottom:3px}
.bgrid b{font-size:16px;font-variant-numeric:tabular-nums}
.bgrid i{display:block;font-style:normal;color:var(--mute);font-size:11.5px;margin-top:2px}
.status-box{margin-top:10px;font-size:13px;line-height:1.55;border:1px solid #2c3a66;background:#141a33;border-radius:8px;padding:9px 11px}
.status-box .mute{color:var(--mute)} .status-box .warnline{color:var(--wait)}
.tfs{display:flex;gap:6px}
.tf{flex:1;background:transparent;color:var(--mute);border:1px solid var(--line);border-radius:8px;padding:8px 0;font:600 13px var(--font);cursor:pointer}
.tf[aria-selected="true"]{color:var(--text);border-color:#4a5688;background:#171c35}
.confirm{margin-top:8px;font-size:13px;line-height:1.5;border-radius:8px;padding:9px 11px;border:1px solid var(--line)}
.confirm.bad{border-color:#6b1f1f;background:#241010}.confirm.bad>b{color:var(--sell)}.confirm.ok>b{color:var(--buy)}
.confirm.ok{border-color:#1f6b3d;background:#10241a}.confirm.wait{border-color:#6b5a1f;background:#241f10}.confirm.na{background:#171a2c}
.confirm ul{list-style:none;padding:0;margin:6px 0 0}.confirm li{display:flex;gap:6px;justify-content:space-between;font-size:12.5px;padding:2px 0}
.confirm .y{color:var(--buy)}.confirm .n{color:var(--sell)}.confirm small{color:var(--mute)}
.statline{font-size:12.5px;line-height:1.55;color:var(--mute);margin:0 0 10px}
.calbox{border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin-bottom:12px;background:#10142a}
.calbox h3{font-size:14px;margin:0 0 4px}.calbox .brow{margin:8px 0}
.offchip{font-size:12px;color:var(--wait);margin-top:4px}
body.onm1 #main, body.onm1 #sumcard, body.onm1 #indcard, body.onm1 #histcard, body.onm1 #brokercard, body.onm1 #riskcard{display:none !important}
#m1view{display:none} body.onm1 #m1view{display:grid;gap:14px}
body.onnews .tfs, body.onnews #main, body.onnews #sumcard, body.onnews #indcard, body.onnews #histcard, body.onnews #brokercard, body.onnews #riskcard{display:none !important}
#newsview{display:none} body.onnews #newsview{display:grid;gap:14px}
#momview{display:none} body.onnews #momview{display:grid;gap:14px}
.evs{display:flex;flex-wrap:wrap;gap:6px}
.ev{background:var(--panel);color:var(--mute);border:1px solid var(--line);border-radius:8px;padding:7px 9px;font:600 12px var(--font);cursor:pointer;text-align:left;line-height:1.35}
.ev.sel{color:var(--text);border-color:#4a5688;background:#171c35}.ev small{display:block;font-weight:500;color:var(--mute)}
.ev.PASCA,.ev.RILIS{border-color:#6b5a1f}.ev.SELESAI{opacity:.6}
.cd{font-size:26px;font-weight:700;font-variant-numeric:tabular-nums;margin:6px 0}
.guard{border:1px solid #6b5a1f;background:#2a2415;color:#f6c453;border-radius:12px;padding:10px 12px;font-size:13px;line-height:1.5}
.calday{margin:14px 0 4px;font-weight:700;font-size:13px;color:var(--text)}
.calslot{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:10px 0 2px;padding-top:8px;border-top:1px dashed var(--line)}
.calrow{display:flex;gap:10px;padding:6px 0}.calrow .cur{flex:0 0 38px;font-weight:700;font-size:12px;color:var(--mute);padding-top:2px}
.calrow .cb{flex:1;min-width:0}.calrow small{color:var(--mute);font-weight:500}.calrow .rd{margin-top:2px}
.cain{width:78px;background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:6px;padding:3px 6px;font:600 13px var(--font)}
.pill{display:inline-block;font-size:12px;font-weight:700;padding:3px 9px;border-radius:999px;border:1px solid var(--line);color:var(--mute)}
.pill.PRA{color:#7aa2ff;border-color:#35508f}.pill.RILIS{color:var(--sell);border-color:#6b2a2a}.pill.PASCA{color:var(--wait);border-color:#6b5a1f}
.sigbox{border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin-top:10px}
.sigbox .dir{font-size:20px;font-weight:700}.sigbox ul{margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55;color:#d6daee}
.mini{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.mini div{background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 10px}.mini small{display:block;color:var(--mute);font-size:11.5px}.mini b{font-size:15px;font-variant-numeric:tabular-nums}
.nin{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0}
.nin label{display:block;font-size:11.5px;color:var(--mute)}
.nin input{width:100%;margin-top:4px;background:var(--bg);color:var(--text);border:1px solid var(--line);border-radius:8px;padding:10px 8px;font:600 16px var(--font)}
.nbtn{background:#1a1d33;color:var(--text);border:1px solid #4a5688;border-radius:8px;padding:10px 14px;font:600 14px var(--font);cursor:pointer;width:100%}
.sur{margin-top:10px;font-size:13px;line-height:1.55;border:1px solid #2c3a66;background:#141a33;border-radius:8px;padding:9px 11px}
.fac{list-style:none;padding:0;margin:8px 0 0;font-size:12.5px;line-height:1.5}
.fac li{padding:4px 0;border-top:1px solid var(--line);color:#d6daee}.fac li:first-child{border-top:0}
.fac b{font-variant-numeric:tabular-nums}
details.fold>summary{cursor:pointer;font-weight:700;font-size:14px;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:10px;color:#d6daee}
details.fold>summary::-webkit-details-marker{display:none}
details.fold>summary::after{content:"+";color:var(--mute);font-size:18px;line-height:1}
details.fold[open]>summary::after{content:"\2212"}
details.fold[open]>summary{margin-bottom:10px}
section.card.foldcard{padding:12px 16px}
section.card.foldcard+section.card.foldcard{margin-top:8px}
details.how summary{cursor:pointer;font-weight:700;font-size:15px}
details.how ol{margin:10px 0 0;padding-left:18px;font-size:13px;line-height:1.6;color:#d6daee}
details.how li{margin-bottom:6px}
.empty{color:var(--mute);font-size:14px;text-align:center;padding:18px 0}
.disc{text-align:center;color:var(--mute);font-size:12px}
a:focus-visible,button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion:reduce){.bar>div{transition:none}}
</style>
</head>
<body>
<main>
  <div class="stick">
  <div class="tabs" role="tablist" aria-label="Pilih instrumen">
    <button class="tab" role="tab" id="tab-XAUUSD" data-sym="XAUUSD">XAUUSD</button>
    <button class="tab" role="tab" id="tab-NASDAQ" data-sym="NASDAQ">NASDAQ</button>
    <button class="tab" role="tab" id="tab-BTCUSD" data-sym="BTCUSD">BTCUSD</button>
    <button class="tab" role="tab" id="tab-NEWS" data-sym="NEWS">NEWS</button>
  </div>
  <div class="tfs" role="tablist" aria-label="Pilih timeframe">
    <button class="tf" role="tab" data-tf="M1">M1</button>
    <button class="tf" role="tab" data-tf="M5">M5</button>
    <button class="tf" role="tab" data-tf="M15">M15</button>
    <button class="tf" role="tab" data-tf="M30">M30</button>
    <button class="tf" role="tab" data-tf="H1">H1</button>
  </div>
  </div>
  <div id="err" class="card error" hidden></div>
  <div id="newsguard" class="guard" hidden></div>
  <section id="newsview"></section>
  <section id="momview"></section>
  <section id="m1view"></section>
  <section class="card" id="main">
    <div class="empty" id="loading">Mengambil data pasar…</div>
  </section>
  <section class="card foldcard" id="brokercard" hidden>
    <details class="fold calbox">
      <summary>Samakan dengan broker / TradingView</summary>
      <p class="note">Isi harga di broker atau chart TradingView (mis. FXCM) sekarang. Aplikasi membandingkannya dengan harga M1 terbaru, lalu menggeser semua harga di layar supaya sejajar. Sinyal tidak berubah, hanya angkanya.</p>
      <div class="brow"><input id="cal" inputmode="decimal" autocomplete="off" placeholder="Harga broker/TV sekarang" aria-label="Harga broker atau TradingView sekarang"><button id="calbtn" type="button">Samakan</button></div>
      <div id="calhint"></div>
      <div id="calout"></div>
    </details>
    <details class="fold calbox" style="margin-bottom:0">
    <summary>Hitung dari harga masuk Anda</summary>
    <p class="note">Harga di broker bisa berbeda dari data aplikasi. Ketik harga saat ini di broker Anda, lalu level Entry, SL, dan TP dihitung ulang dari jarak poin sinyal.</p>
    <div class="brow"><input id="bp" inputmode="decimal" autocomplete="off" placeholder="mis. 29011.91" aria-label="Harga di broker Anda"><button id="bclear" type="button">Hapus</button></div>
    <div class="brow"><input id="sp" inputmode="decimal" autocomplete="off" placeholder="Spread broker (poin), mis. 0.36" aria-label="Spread broker dalam poin"></div>
    <div id="bout"></div>
    </details>
  </section>
  <section class="card foldcard" id="riskcard" hidden>
    <details class="fold">
    <summary>Manajemen risiko · <span id="rkname"></span></summary>
    <p class="note" id="rkprof"></p>
    <p class="note">Isi berurutan: saldo akun · risiko per trade (%) · nilai per 1,00 poin untuk 1 lot (selalu USD). Untuk akun cent (USC), centang kotak di bawah dan isi saldo dalam USC. Tersimpan di perangkat ini, terpisah untuk tiap instrumen.</p>
    <div class="brow"><input id="rkbal" inputmode="decimal" autocomplete="off" placeholder="Saldo akun (USD)" aria-label="Saldo akun"><input id="rkpct" inputmode="decimal" autocomplete="off" placeholder="Risiko per trade (%)" aria-label="Risiko per trade dalam persen"></div>
    <label class="note" style="display:flex;gap:8px;align-items:center;margin:6px 0"><input type="checkbox" id="rkcent" style="width:auto"> Akun cent: saldo dan hasil dalam USC</label>
    <div class="brow"><input id="rkpv" inputmode="decimal" autocomplete="off" placeholder="Nilai per 1,00 poin per 1 lot (USD)" aria-label="Nilai per poin per lot"></div>
    <div id="rkout"></div>
    </details>
  </section>
  <section class="card" id="sumcard" hidden>
    <h2>Ringkasan teknikal</h2>
    <p class="summary" id="summary"></p>
    <p class="warn" id="warn" hidden></p>
  </section>
  <section class="card" id="indcard" hidden>
    <h2>Indikator</h2>
    <div class="ind" id="ind"></div>
  </section>
  <section class="card" id="histcard" hidden>
    <h2>Riwayat sinyal (dihitung ulang dari data candle)</h2>
    <p class="statline" id="stats"></p>
    <table class="hist"><thead><tr><th>Terbit (UTC)</th><th>Arah</th><th>Entry</th><th>Hasil</th></tr></thead>
    <tbody id="hist"></tbody></table>
  </section>
  <div class="status"><span><i class="dot" id="dot"></i><span id="stat">menghubungkan…</span></span><span id="src"></span></div>
  <p class="disc">Bukan saran investasi. Trading berisiko. Level dihitung dari ATR dan indikator, bukan prediksi harga.<br>Versi <span id="appver">19.44</span> NEWS + FIB · dual-instrument: 7 setup / 3 keluarga strategi + filter VWAP/ADX/ATR + konfirmasi M1 wajib + proteksi entry terlambat + risiko terpisah + sinyal news BUY/SELL · data langsung dari MT5 (EA) + notifikasi</p>
</main>

<script>
const $ = id => document.getElementById(id);
const fmt = (n, d=2) => n == null ? "–" : Number(n).toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d});
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let last = null;
const SYMS = ["XAUUSD","NASDAQ","BTCUSD","NEWS"];
const TFS = ["M1","M5","M15","M30","H1"];
const [h1_, h2_] = location.hash.replace("#","").toUpperCase().split("-");
let cur = SYMS.includes(h1_) ? h1_ : "XAUUSD";
let curTF = TFS.includes(h2_) ? h2_ : "H1";
let seq = 0, lastConfirm = null;
function loadOff(sym){ try{ const j = JSON.parse(ls("cal_"+sym)||"null"); return j && isFinite(j.v) ? j : null; }catch(e){ return null; } }
let OFF = null;                                   // diisi setelah ls() siap (lihat bawah)
let SHARED = null;                                // true = penyesuaian juga dipakai notifikasi ntfy (Redis terpasang)
const NATIVE = () => !!(last && last.signal && last.signal.broker_native);   // harga langsung dari MT5: tanpa penyesuaian
const adj = x => (OFF && x!=null && !NATIVE()) ? x + OFF.v : x;
const fmtP = (n, d=2) => n == null ? "–" : Number(n).toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d,useGrouping:false});
const fp = (x,d=2) => fmtP(adj(x),d);

function activeOf(sig){ return sig && sig.tracking ? sig.tracking.active : null; }
function levelsOf(sig){ const A = activeOf(sig); return sig && sig.tracking ? (A ? A.levels : null) : (sig && sig.levels); }
const OUT = {SL:"Kena SL", TP3:"TP3 tercapai", EXPIRED:"Kedaluwarsa", REVERSED:"Berbalik arah", OPEN:"Pasar tutup", ACTIVE:"Aktif"};
function outText(o, tp){ let t = OUT[o] || o; if(tp>0 && (o==="SL"||o==="EXPIRED"||o==="REVERSED"||o==="ACTIVE"||o==="OPEN")) t += " · TP"+tp+" tercapai"; return t; }
function ageText(h){ return h<1 ? Math.max(1,Math.round(h*60))+" menit" : (Math.round(h*10)/10)+" jam"; }
function leftText(h){ return h<1 ? Math.max(0,Math.round(h*60))+" menit" : Math.round(h*10)/10+" jam"; }

function chartSVG(sig){
  const pts = sig.chart, L = levelsOf(sig);
  const W=420,H=190,pl=6,pr=52,pt=8,pb=8;
  let vals = pts.map(p=>p.c);
  if(L){ vals = vals.concat([L.entry, L.stop_loss, ...L.tp]); }
  let lo=Math.min(...vals), hi=Math.max(...vals), pad=(hi-lo)*.06||1; lo-=pad; hi+=pad;
  const x=i=>pl+i*(W-pl-pr)/(pts.length-1), y=v=>pt+(hi-v)*(H-pt-pb)/(hi-lo);
  const path = pts.map((p,i)=>(i?"L":"M")+x(i).toFixed(1)+" "+y(p.c).toFixed(1)).join("");
  let g = `<path d="${path}" fill="none" stroke="#c9cfee" stroke-width="1.6" stroke-linejoin="round"/>`;
  const line=(v,c,l,dash)=>`<line x1="${pl}" x2="${W-pr}" y1="${y(v)}" y2="${y(v)}" stroke="${c}" stroke-width="1" ${dash?'stroke-dasharray="4 3"':''}/>
    <text x="${W-pr+4}" y="${y(v)+3.5}" fill="${c}" font-size="10">${l}</text>`;
  if(L){
    g += line(L.entry,"#8b93b3","Entry",true) + line(L.stop_loss,"#f87171","SL",true);
    L.tp.forEach((v,i)=>{ g += line(v,"#4ade80","TP"+(i+1),true); });
  }
  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Grafik harga penutupan H1, 48 candle terakhir">${g}</svg>`;
}

function showGuard(list){
  const g = $("newsguard"); if(!g) return;
  const t = (list||[]).map(x=>x.text);
  g.hidden = !t.length || cur==="NEWS"; g.textContent = "⚠ " + t.join(" ⚠ ");
}
const FIBST = {
  IN_ZONE:{cls:"ok", t:"DI ZONA ENTRY"}, WAIT_PULLBACK:{cls:"wait", t:"MENUNGGU PULLBACK"},
  DEEP:{cls:"bad", t:"LEWAT ENTRY · dekat SL"}, INVALID:{cls:"bad", t:"SETUP BATAL"},
  EXTENDED:{cls:"bad", t:"SUDAH LEWAT · jangan kejar"}, NO_SETUP:{cls:"wait", t:"BELUM ADA KAKI FIB"}
};
function rzTxt(f,i){
  const z=f.rr_zone; if(!z) return fmt(f.rr[i]);
  const a=z[0][i], b=z[1][i]; return a==null||b==null ? "-" : (a===b ? fmt(a) : fmt(a)+"–"+fmt(b));
}
function fibTfBox(tfs){
  if(!tfs || !Object.keys(tfs).length) return "";
  const rows = Object.entries(tfs).map(([t,x])=>{
    const st = FIBST[x.status] || {cls:"wait", t:esc(x.status)};
    return `<tr><td><b>${esc(t)}</b></td><td class="${x.direction}">${esc(x.direction)}</td><td>${st.t}</td>
      <td>${esc(x.draw_label||"")}<br><small>${fp(x.start)} → ${fp(x.end)}</small></td><td>${fp(x.zone.from)} – ${fp(x.zone.to)}</td><td>${x.order?fp(x.order.entry)+" · "+fp(x.order.sl):fp(x.stop_loss)}</td></tr>`;
  }).join("");
  return `<details class="note-box" style="margin-top:12px"><summary><b>Fib tiap timeframe (M15–H4)</b></summary>
    <div style="overflow-x:auto;margin-top:8px"><table><thead><tr><th>TF</th><th>Arah</th><th>Status</th><th>Tarik · kaki</th><th>Area entry</th><th>Limit · SL</th></tr></thead><tbody>${rows}</tbody></table></div>
    <p class="note">Kaki dipilih otomatis dari pivot terbaru di tiap timeframe (H4 dari gabungan candle). Bandingkan dengan garis yang Anda tarik di TradingView; bila beda, atur FIB_PIVOT / FIB_MIN_ATR. Aplikasi tidak bisa membaca gambar di TradingView.</p></details>`;
}
function orderBox(f){
  const o = f.order; if(!o) return "";
  const buy = o.side==="BUY_LIMIT", ob = f.ob;
  const src = ob ? `${ob.type==="demand"?"OB demand":"OB supply"} ${fp(ob.bottom)} – ${fp(ob.top)}` : "OB tidak ditemukan di zona · memakai level entry Fib";
  const warn = o.limit_ok ? "" : `<div class="sub warnline" style="margin-top:4px">Harga sudah di dalam OB: limit tidak bisa dipasang, tunggu atau pakai market.</div>`;
  return `<div class="note-box" style="margin-top:8px"><b>${buy?"BUY LIMIT":"SELL LIMIT"} siap pasang</b> <small>(tanpa menunggu konfirmasi)</small>
    <div class="grid" style="margin-top:8px">
      <div class="cell"><small>${buy?"Buy limit":"Sell limit"}</small><b>${fp(o.entry)}</b></div>
      <div class="cell"><small>Stop loss</small><b class="sl">${fp(o.sl)}</b></div>
    </div>
    <div class="sub" style="margin-top:6px">${src} · risiko ${fmt(o.risk_points)} poin · RR 1:${o.rr.map(x=>fmt(x)).join(" / ")}</div>${warn}</div>`;
}
function fibBox(f){
  if(!f || !f.enabled) return "";
  const st = FIBST[f.status] || {cls:"wait", t:esc(f.status)};
  if(!f.direction) return `<div class="note-box" style="margin-top:12px"><b>Setup Fib Retracement</b><div class="sub">${esc(f.note||"")}</div></div>`;
  const al = f.aligned_with_engine;
  const alTxt = curTF==="M1" ? "" : al==null ? "Sinyal utama: belum ada arah." : (al ? "Searah dengan sinyal utama." : "BERLAWANAN dengan sinyal utama.");
  const rows = (f.levels||[]).map(x=>`<div class="cell"><small>${esc(x.level)} · ${esc(x.role)}</small><b>${fp(x.price)}</b></div>`).join("");
  const dead = f.status==="INVALID" || f.status==="EXTENDED";
  const qual = (f.struct?`<div class="sub" style="margin-top:6px">${f.struct.ok?"✓":"⚠"} ${esc(f.struct.text)}</div>`:"")
             + (f.div?`<div class="sub" style="margin-top:4px">✓ ${esc(f.div.text)}</div>`:"");
  const inner = `<b>Setup Fib Retracement · ${esc(f.direction)} (tarik ${esc(f.leg.draw_label||f.leg.draw)})</b>
    <div class="sub"><span class="warnline" style="font-weight:700">${st.t}</span> · ${esc(f.note||"")}</div>
    ${orderBox(f)}${qual}
    <div class="grid" style="margin-top:8px">
      <div class="cell"><small>Area entry (0.63–0.78)</small><b>${fp(f.zone.from)} – ${fp(f.zone.to)}</b></div>
      <div class="cell"><small>Titik balik (0.03)</small><b>${fp(f.turn)}</b></div>
      <div class="cell"><small>Stop loss</small><b class="sl">${fp(f.stop_loss)}</b></div>
      <div class="cell"><small>TP1 · RR 1:${rzTxt(f,0)}</small><b class="tp">${fp(f.tp[0])}</b></div>
      <div class="cell"><small>TP2 · RR 1:${rzTxt(f,1)}</small><b class="tp">${fp(f.tp[1])}</b></div>
      <div class="cell"><small>TP3 · RR 1:${rzTxt(f,2)}</small><b class="tp">${fp(f.tp[2])}</b></div>
    </div>
    <div class="sub" style="margin-top:8px">Kaki ${fp(f.leg.start)} → ${fp(f.leg.end)} (${fmt(f.leg.range)} poin) · posisi harga di fib ${fmt(f.ratio,2)} · ${alTxt}</div>
    <details style="margin-top:8px"><summary class="sub">Semua level Fib</summary><div class="grid" style="margin-top:8px">${rows}</div></details>
    <p class="note">Kecenderungan dari struktur harga, bukan prediksi. Level dihitung ulang tiap candle tertutup.</p>`;
  if(!dead){ const live = f.status==="WAIT_PULLBACK" || f.status==="IN_ZONE";
    return `<div class="note-box${live?" fib-live"+(f.status==="IN_ZONE"?" inzone":""):""}" style="margin-top:12px">${inner}</div>`; }
  return `<details class="note-box" style="margin-top:12px"><summary class="sub"><b>Fib ${esc(f.direction)} (${esc(f.leg.draw_label||f.leg.draw)})</b> · ${st.t} <small>(tidak aktif, ketuk untuk detail)</small></summary><div style="margin-top:8px">${inner}</div></details>`;
}
function engineBox(se){
  if(!se) return "";
  const fam = se.families||{}, ctx = se.context||{};
  const min = se.minimum_votes||2, total = Object.keys(fam).length||3;
  const names = side => Object.entries(fam).filter(([k,v])=>v===side).map(([k])=>k);
  const buy = names("BUY"), sell = names("SELL");
  const lead = buy.length>=sell.length ? ["BUY",buy] : ["SELL",sell];
  const n = lead[1].length, ok = se.status==="CONFIRMED";
  const adxMin = ctx.adx_min ?? 10, why = [];
  if(n < min) why.push(`butuh ${min} keluarga searah`);
  if(ctx.adx!=null && ctx.adx < adxMin) why.push(`ADX ${esc(ctx.adx)} di bawah ${esc(adxMin)}`);
  if(ctx.volatility_expansion===false) why.push("volatilitas belum melebar");
  const head = ok ? `${esc(lead[0])} · ${esc(se.votes)}/${total} keluarga searah`
    : (n ? `Baru ${esc(lead[0])} ${n}/${total} keluarga (${esc(lead[1].join(", "))})` : "Belum ada keluarga yang memberi arah");
  const detail = `<div class="grid" style="margin-top:8px">${Object.entries(se.strategies||{}).map(([name,side])=>`<div class="cell"><small>${esc(name)}</small><b class="${['BUY','SELL','WAIT'].includes(side)?side:''}">${esc(side)}</b></div>`).join("")}</div>
    <div class="sub" style="margin-top:8px">Keluarga: ${Object.entries(fam).map(([k,v])=>`${esc(k)} ${esc(v)}`).join(" · ")} · VWAP ${esc(ctx.vwap??"–")} · ADX ${esc(ctx.adx??"–")}. Minimal ${min} keluarga berbeda harus searah; tujuh setup digabung agar setup sekeluarga tidak dihitung berulang.</div>`;
  return `<div class="note-box" style="margin-top:12px"><b>Mesin strategi · ${ok?"SINYAL":"TUNGGU"}</b>
    <div class="sub">${head}${!ok && why.length ? " · belum karena: "+why.join("; ") : ""}</div>
    <details><summary class="sub" style="cursor:pointer">Detail 7 setup</summary>${detail}</details></div>`;
}
function fibBoxes(fib){
  if(!fib) return "";
  const list = [fib, fib.alt].filter(Boolean);
  const isDead = x => x.status==="INVALID" || x.status==="EXTENDED";
  list.sort((a,b)=>Number(isDead(a))-Number(isDead(b)));           // setup aktif di atas, yang batal/lewat di bawah
  return list.map(fibBox).join("");
}
function render(s){
  const sig = s.signal;
  showGuard(s.news_guard);
  $("err").hidden = !s.error;
  if(s.error) $("err").textContent = "Data belum bisa diambil: " + s.error + (sig ? " (menampilkan sinyal terakhir yang berhasil)" : "");
  if(!sig){ $("loading").textContent = s.error ? "Belum ada data. Aplikasi mencoba lagi otomatis." : "Server baru bangun, mengambil data pasar (sekitar 1 menit)…"; return; }
  const A = activeOf(sig), L = levelsOf(sig), closed = !!sig.market_closed;
  const d = A ? A.direction : sig.direction;
  const badgeCls = closed ? "CLOSED" : d, badgeTxt = closed ? "TUTUP" : (A ? d : (d==="WAIT" ? "TUNGGU" : d));
  const conf = A ? A.confidence : sig.confidence;
  const live = sig.live_price ?? sig.price;
  let status = "";
  if(A){
    const mv = A.move_points, R = A.levels.risk_points;
    const tpTxt = A.tp_hit>0 ? "TP"+A.tp_hit+" sudah tercapai" : "belum ada TP tercapai";
    status = `<div class="status-box"><b>Sinyal ${A.direction} aktif</b>, terbit ${ageText(A.age_hours)} lalu. Level dikunci saat terbit. Masuk hanya setelah M1 menyatakan ENTRY SIAP.<br>
      Harga sekarang ${fp(live)} (${mv>0?"+":""}${fmt(mv)} poin dari entry) · ${tpTxt}.<br>
      Berlaku sampai SL, TP3, atau sekitar ${leftText(Math.max(0,A.expires_in_hours))} lagi.
      ${sig.direction!==A.direction && !closed ? `<br><span class="mute">Indikator saat ini: ${sig.direction==="WAIT"?"TUNGGU":sig.direction} (skor ${sig.score>0?"+":""}${sig.score}). Sinyal tetap berlaku sampai berakhir.</span>`:""}
      ${mv>R ? `<br><span class="warnline">Harga sudah bergerak lebih dari 1R dari entry. Masuk sekarang berarti RR lebih kecil dari yang tertera.</span>`:""}</div>
      <div id="confbox"></div>`;
  }
  const cells = L ? `
    <div class="cell"><small>Entry</small><b>${fp(L.entry)}</b></div>
    <div class="cell"><small>Stop loss</small><b class="sl">${fp(L.stop_loss)}</b></div>
    <div class="cell"><small>Take profit 1 · RR 1:${L.rr[0]}</small><b class="tp">${fp(L.tp[0])}</b></div>
    <div class="cell"><small>Take profit 2 · RR 1:${L.rr[1]}</small><b class="tp">${fp(L.tp[1])}</b></div>
    <div class="cell"><small>Take profit 3 · RR 1:${L.rr[2]}</small><b class="tp">${fp(L.tp[2])}</b></div>
    <div class="cell"><small>Jarak risiko</small><b>${fmt(L.risk_points)}</b></div>` : "";
  $("main").innerHTML = `
    <div class="top"><div><h1>${esc(sig.label || sig.symbol)}</h1><div class="sub">${esc(sig.timeframe)} · candle tertutup ${esc(sig.candle_time.slice(0,16).replace("T"," "))} UTC</div></div>
    <span class="badge ${badgeCls}">${badgeTxt}</span></div>
    <div class="price">${fp(live)}</div>
    ${sig.broker_native?`<div class="offchip" style="color:var(--buy)">Harga langsung dari MT5 kamu (${esc(sig.broker_symbol||"")}) · tidak perlu disamakan</div>`
      :(OFF?`<div class="offchip">Harga disesuaikan ke broker/TradingView (${OFF.v>0?"+":""}${fmt(OFF.v)} dari data aplikasi)</div>`:"")}
    ${status}
    ${sig.note?`<div class="note-box">${esc(sig.note)}</div>`:""}
    <div class="chart">${chartSVG(sig)}</div>
    ${L?`<div class="legend"><span><i style="background:#8b93b3"></i>Entry</span><span><i style="background:#f87171"></i>Stop loss</span><span><i style="background:#4ade80"></i>Take profit</span></div>`:""}
    ${L?`<div class="grid" style="margin-top:12px">${cells}</div>`:`<p class="empty">${closed?"Pasar tampaknya tutup.":"Belum ada setup yang cukup selaras."} Tidak ada level entry saat ini.<br><small>Kotak konfirmasi M1 akan muncul di sini begitu ada sinyal BUY atau SELL aktif.</small></p>`}
    <div style="margin-top:14px"><div class="row"><span>Tingkat keyakinan${A?" (saat terbit)":""}</span><b>${conf}%</b></div>
    <div class="bar" role="progressbar" aria-valuenow="${conf}" aria-valuemin="0" aria-valuemax="100"><div style="width:${conf}%"></div></div>
    <p class="note">Keselarasan strategi${A?" (saat terbit)":""}, bukan peluang profit.</p></div>
    ${engineBox(sig.strategy_engine)}
    ${fibBoxes(sig.fib)}${fibTfBox(s.fib_tfs)}`;
  $("sumcard").hidden = false; $("summary").textContent = s.summary || "";
  $("warn").hidden = !sig.warnings.length; $("warn").textContent = sig.warnings.join(" · ");
  const i = sig.indicators;
  $("ind").innerHTML = [["EMA 20",fp(i.ema20)],["EMA 50",fp(i.ema50)],["EMA 100",fp(i.ema100)],
    ["RSI 14",fmt(i.rsi14,1)],["ATR 14",fmt(i.atr14)],["24 jam",i.change_24h_pct==null?"–":(i.change_24h_pct>0?"+":"")+fmt(i.change_24h_pct)+"%"]]
    .map(([a,b])=>`<div>${a}<b>${b}</b></div>`).join("");
  $("indcard").hidden = false;
  $("src").textContent = "Sumber: " + sig.source;
  renderConfirm();
  updateBroker();
  updateRisk();
}

const CF = {
  CONFIRMED:{cls:"ok",  t:"ENTRY SIAP · M1 terkonfirmasi"},
  WAIT:{cls:"wait",     t:"MENUNGGU KONFIRMASI M1 · jangan entry dulu"},
  CHASED:{cls:"bad",    t:"TERLAMBAT · harga sudah mengejar, lewati setup ini"},
  LATE:{cls:"bad",      t:"TERLAMBAT · batas waktu entry lewat, lewati setup ini"},
  INVALID:{cls:"bad",   t:"SETUP BATAL · harga sudah menyentuh SL"}
};
function renderConfirm(){
  const box = $("confbox"); if(!box) return;
  const A = activeOf(last && last.signal);
  if(!A){ box.innerHTML = ""; updateRisk(); return; }
  const j = lastConfirm, c = j && j.signal_time === A.time ? j.confirm : null;
  if(!c){ box.innerHTML = '<div class="confirm na">Konfirmasi M1: memuat…</div>'; updateRisk(); return; }
  if(!c.checks){ box.innerHTML = `<div class="confirm na"><b>Konfirmasi M1 belum tersedia: jangan entry dulu.</b><br>${esc(c.message||"")}</div>`; updateRisk(); return; }
  const ok = c.state === "CONFIRMED", m = CF[c.state] || CF.WAIT;
  const items = c.checks.map(x=>{
    const det = x.parts ? x.parts.map(p=>p.label+" "+(p.price ? fp(p.v) : fmt(p.v, p.d ?? 2))).join(" · ") : x.detail;
    return `<li><span>${x.ok?'<span class="y">✔</span>':'<span class="n">✖</span>'} ${esc(x.name)}</span><small>${esc(det)}</small></li>`; }).join("");
  const first = c.first_time ? `<br><small>${ok?"Pertama terkonfirmasi":"Sempat terkonfirmasi"} pukul ${esc(c.first_time.slice(11,16))} UTC di sekitar ${fp(c.first_price)}${ok?"":" (kini belum)"}.</small>` : "";
  const V = ok && c.live_levels ? c.live_levels : null;
  const live = V ? `<div class="grid" style="margin-top:8px">
      <div class="cell"><small>Entry sekarang (M1)</small><b>${fp(V.entry)}</b></div>
      <div class="cell"><small>Stop loss</small><b class="sl">${fp(V.stop_loss)}</b></div>
      ${V.tp.map((v,i)=>`<div class="cell"><small>TP${i+1} · RR 1:${V.rr[i]}</small><b class="tp">${fp(v)}</b></div>`).join("")}
      <div class="cell"><small>Jarak risiko</small><b>${fmt(V.risk_points)}</b></div></div>` : "";
  const meta = [c.chase_r!=null ? `Harga ${c.chase_r>0?"+":""}${fmt(c.chase_r)}R dari entry sinyal (batas ${fmt(c.zone_r)}R)` : "",
                c.minutes_left!=null && c.state!=="LATE" ? `sisa waktu entry ${Math.round(c.minutes_left)} menit` : ""].filter(Boolean).join(" · ");
  box.innerHTML = `<div class="confirm ${m.cls}"><b>${m.t}</b>${ok?` · harga M1 ${fp(c.price)}`:""}
    ${c.reason?`<br><span>${esc(c.reason)}</span>`:""}${live}<ul>${items}</ul>${meta?`<small>${esc(meta)}</small>`:""}${first}
    <br><small>Aturan heuristik, bukan jaminan. Sumber M1: ${esc(c.source||"–")}.</small>${c.warning?`<br><small>${esc(c.warning)}</small>`:""}</div>`;
  updateRisk();
}
async function loadConfirm(my){
  const A = activeOf(last && last.signal);
  if(!A){ lastConfirm = null; renderConfirm(); return; }
  try{
    const r = await fetch(`/api/confirm?symbol=${cur}&tf=${curTF}`,{cache:"no-store"}); const j = await r.json();
    if(my!==seq) return; lastConfirm = j;
  }catch(e){ if(my!==seq) return; lastConfirm = {signal_time:A.time, confirm:{state:"ERROR", message:"Tidak bisa menghubungi server."}}; }
  renderConfirm();
}

function updateRisk(){
  const card = $("riskcard"), out = $("rkout"), sig = last && last.signal;
  if(!card) return;
  if(!sig || !sig.risk_profile){ card.hidden = true; return; }
  const p = sig.risk_profile, k = sig.symbol; card.hidden = false;
  $("rkname").textContent = sig.label || k;
  $("rkprof").textContent = `SL dinamis: struktur 8 candle + buffer ${p.sl_buffer} ATR, dibatasi ${p.sl_min}–${p.sl_max} ATR (cadangan ${p.atr_mult} ATR). TP = ${p.rr.join(" / ")} × risiko. Batas mengejar ${p.zone_r}R. Entry hanya dalam ${p.max_age_bars} candle ${sig.timeframe} setelah sinyal terbit.`;
  if(card.dataset.sym !== k){                       // isi ulang hanya saat ganti instrumen (jangan menimpa ketikan)
    card.dataset.sym = k;
    $("rkbal").value = ls("rkbal") || "";
    $("rkpct").value = ls("rkpct_"+k) || p.risk_pct;
    $("rkpv").value  = ls("rkpv_"+k)  || p.point_value;
  }
  const A = activeOf(sig), j = lastConfirm, c = j && A && j.signal_time === A.time ? j.confirm : null;
  const LV = c && c.state === "CONFIRMED" && c.live_levels ? c.live_levels : levelsOf(sig);
  const bal = parseFloat(String($("rkbal").value).replace(",",".")), pct = parseFloat(String($("rkpct").value).replace(",",".")), pv = parseFloat(String($("rkpv").value).replace(",","."));
  if(!LV){ out.innerHTML = '<p class="note">Belum ada level aktif. Hitungan lot muncul saat ada sinyal.</p>'; return; }
  if(!(bal>0 && pct>0 && pv>0)){ out.innerHTML = '<p class="note">Isi saldo, risiko %, dan nilai poin untuk menghitung lot.</p>'; return; }
  const cent = !!($("rkcent") && $("rkcent").checked), U = cent ? "USC" : "USD", X = cent ? 100 : 1;   // pv selalu USD; saldo dan hasil mengikuti satuan akun
  const balUsd = cent ? bal/100 : bal;
  const spd = sig.broker_spread > 0 ? sig.broker_spread : 0, RP = LV.risk_points + spd;   // keluar di harga bid: spread ikut jadi risiko
  const amt = balUsd*pct/100, raw = amt/(RP*pv), lots = Math.floor(raw*100+1e-9)/100;
  const minLoss = 0.01*RP*pv, minPct = minLoss/balUsd*100, over = minLoss > amt*1.0000001;
  out.innerHTML = `<div class="grid" style="margin-top:8px">
    <div class="cell"><small>Risiko uang (${pct}% saldo)</small><b>${fmt(amt*X)} ${U}</b></div>
    <div class="cell"><small>Jarak SL${c && c.state==="CONFIRMED" ? " (dari M1)" : " (sinyal)"}</small><b>${fmt(LV.risk_points)}</b></div>
    <div class="cell"><small>Lot maksimum</small><b>${lots.toFixed(2)}</b></div>
    <div class="cell"><small>Rugi bila SL${spd>0?" (termasuk spread "+fmt(spd)+")":""}</small><b class="sl">${fmt(lots*RP*pv*X)} ${U}</b></div>
    <div class="cell"><small>Rugi bila SL di lot minimum 0,01</small><b class="${over?"sl":""}">${fmt(minLoss*X)} ${U} (${fmt(minPct,1)}% saldo)</b></div></div>
    ${over ? `<p class="note" style="color:var(--sell)"><b>Setup ini tidak muat di saldo Anda.</b> Lot terkecil 0,01 saja sudah merugi ${fmt(minLoss*X)} ${U} (${fmt(minPct,1)}% saldo) bila SL kena, sedangkan batas risiko Anda ${pct}% = ${fmt(amt*X)} ${U}. Lewati setup ini, naikkan saldo, atau cari instrumen/broker dengan nilai per poin yang lebih kecil. Jangan membulatkan lot ke atas.</p>` : ""}
    <p class="note">${pct>2?"Risiko di atas 2% per trade tergolong agresif. ":""}Nilai per poin per lot berbeda antar broker: cek spesifikasi kontrak simbol Anda. Lot dibulatkan ke bawah 0,01; periksa lot minimum dan margin di broker.</p>`;
}
["rkbal","rkpct","rkpv"].forEach(id=>{ const el = $(id); if(el) el.addEventListener("input", ()=>{
  const k = cur; if(id==="rkbal") ls("rkbal", el.value.trim()); else ls(id+"_"+k, el.value.trim());
  updateRisk(); }); });
{ const ce = $("rkcent"); if(ce){ ce.checked = ls("rkcent")==="1"; ce.addEventListener("change", ()=>{ ls("rkcent", ce.checked ? "1" : ""); updateRisk(); }); } }

function ls(k,v){ try{ if(v===undefined) return localStorage.getItem(k)||""; if(v) localStorage.setItem(k,v); else localStorage.removeItem(k); }catch(e){ return ""; } }
function parsePrice(raw, ref){
  const t = String(raw).replace(/\s/g,"");
  if(!t) return null;
  const c = [
    parseFloat(t.replace(/,/g,"")),                          // 29,011.91 atau 29011.91
    parseFloat(t.replace(/\./g,"").replace(",",".")),         // 29.011,91
    parseFloat(t.replace(/[.,](?=.*[.,])/g,"").replace(",","."))  // 29.011.91 (pemisah campur)
  ].filter(x=>isFinite(x)&&x>0);
  if(!c.length) return null;
  return c.sort((a,b)=>Math.abs(Math.log(a/ref))-Math.abs(Math.log(b/ref)))[0];   // ambil yang paling dekat harga acuan
}
function updateBroker(){
  const card=$("brokercard"), out=$("bout");
  const sig = last && last.signal, L = levelsOf(sig);
  if(!sig){ card.hidden = true; return; }
  const ref = adj(sig.live_price ?? sig.price);
  card.hidden = false;
  if(!L){
    out.innerHTML = '<p class="note">Belum ada level untuk dihitung ulang ('+(sig.market_closed?"pasar tampaknya tutup":"belum ada sinyal BUY atau SELL")+'). Kartu ini menghitung otomatis begitu sinyal BUY atau SELL muncul.</p>';
    return;
  }
  const spMan = parseFloat(String($("sp").value).replace(",",".")), spAuto = sig.broker_spread;
  const spRaw = (isFinite(spMan) && spMan>0) ? spMan : (spAuto>0 ? spAuto : NaN), spSrc = (isFinite(spMan) && spMan>0) ? "" : " (dibaca dari MT5)";
  const spHtml = (isFinite(spRaw) && spRaw>0) ? (()=>{ const pct = spRaw/L.risk_points*100;
    return `<p class="${pct>20?"warn":"note"}" style="margin-top:10px">Spread ${fmt(spRaw)} poin${spSrc} = ${pct.toFixed(0)}% dari jarak SL (${fmt(L.risk_points)} poin).${pct>20?" Spread sebesar ini sangat mengurangi RR di timeframe kecil. Pertimbangkan tidak masuk.":""}</p>`; })() : "";
  const raw = $("bp").value, p = parsePrice(raw, ref);
  if(!raw.trim()){ out.innerHTML = spHtml; return; }
  if(p==null){ out.innerHTML='<p class="note" style="color:var(--sell)">Angka belum terbaca. Contoh: 29011.91</p>'; return; }
  const sl = L.stop_loss - L.entry, tp = L.tp.map(x=>x-L.entry);
  const sg = v => (v>0?"+":"")+fmt(v);
  const gap = Math.abs(p/ref-1)*100;
  out.innerHTML = `
    <div class="bgrid">
      <div><small>Entry (harga broker)</small><b>${fmtP(p)}</b></div>
      <div><small>Stop loss</small><b class="sl">${fmtP(p+sl)}</b><i>${sg(sl)} poin</i></div>
      <div><small>Take profit 1</small><b class="tp">${fmtP(p+tp[0])}</b><i>${sg(tp[0])} poin</i></div>
      <div><small>Take profit 2</small><b class="tp">${fmtP(p+tp[1])}</b><i>${sg(tp[1])} poin</i></div>
      <div><small>Take profit 3</small><b class="tp">${fmtP(p+tp[2])}</b><i>${sg(tp[2])} poin</i></div>
      <div><small>Selisih ke harga aplikasi</small><b>${fmt(p-ref)}</b><i>${gap.toFixed(2)}%</i></div>
    </div>
    ${gap>0.5?'<p class="warn">Harga broker berbeda cukup jauh dari harga acuan sinyal ('+gap.toFixed(2)+'%). Sinyal mungkin sudah tidak relevan, atau angkanya salah ketik.</p>':""}${spHtml}`;
}
$("bp").addEventListener("input",()=>{ ls("bp_"+cur,$("bp").value.trim()); updateBroker(); });
$("sp").addEventListener("input",()=>{ ls("sp_"+cur,$("sp").value.trim()); updateBroker(); });
$("bclear").addEventListener("click",()=>{ $("bp").value=""; $("sp").value=""; ls("bp_"+cur,""); ls("sp_"+cur,""); updateBroker(); });

let calMsg = "";
function renderCal(){
  const out = $("calout"); if(!out) return;
  if(NATIVE()){ out.innerHTML = '<p class="note" style="color:var(--buy)">Tab ini memakai harga langsung dari MT5 kamu, jadi penyesuaian tidak dipakai. Bila MT5/VPS mati, aplikasi kembali ke sumber lama dan penyesuaian di bawah aktif lagi.</p>' + (OFF?`<p class="note">Penyesuaian tersimpan: ${OFF.v>0?"+":""}${fmt(OFF.v)} poin.</p>`:""); return; }
  if(!OFF){ out.innerHTML = calMsg; return; }
  const mins = Math.round((Date.now() - OFF.t)/60000);
  const old = mins > 360;
  out.innerHTML = calMsg + `<p class="note"><b>Aktif:</b> semua harga digeser ${OFF.v>0?"+":""}${fmt(OFF.v)} poin (broker/TV − data aplikasi), dikalibrasi ${mins<1?"baru saja":mins+" menit lalu"}${OFF.exact?` dari candle yang sama (${wibClock(OFF.pt)} WIB), jadi tepat`:""}.
    ${OFF.age>120?`<br>Pembanding: harga aplikasi ${OFF.price!=null?fmtP(OFF.price):""}${OFF.pt?" pukul "+wibClock(OFF.pt)+" WIB":""} (data tertinggal ${Math.round(OFF.age/60)} menit). Bila yang kamu ketik harga MT5 <i>sekarang</i>, hasilnya perkiraan.`:""}
    ${old?`<br><span style="color:var(--wait)">Kalibrasi sudah lama. Ulangi bila selisih berubah (mis. pergantian kontrak atau spread melebar).</span>`:""}
    ${SHARED===true?'<br><span style="color:var(--buy)">Notifikasi ntfy ikut memakai penyesuaian ini.</span>':""}
    ${SHARED===false?'<br><span style="color:var(--wait)">Notifikasi ntfy BELUM ikut disesuaikan: penyimpanan bersama (Upstash Redis) belum dipasang di Vercel.</span>':""}
    <br><button id="caloff" type="button" style="margin-top:6px;background:var(--panel);color:var(--mute);border:1px solid var(--line);border-radius:8px;padding:6px 12px;font:600 13px var(--font)">Matikan penyesuaian</button></p>`;
  $("caloff").addEventListener("click",()=>{ OFF = null; calMsg = ""; ls("cal_"+cur,""); const t = Date.now(); ls("caloff_t_"+cur, String(t)); saveOffServer(cur, null, t); repaint(); });
}
function saveOffServer(sym, rec, t){
  if(SHARED===false) return;
  fetch("/api/offset",{method:"POST",headers:{"Content-Type":"application/json"},
    body:JSON.stringify({symbol:sym, v: rec ? rec.v : null, t: rec ? rec.t : (t||Date.now())})})
    .then(r=>r.json()).then(j=>{ SHARED = !!j.shared; renderCal(); }).catch(()=>{});
}
function syncOffset(sym, n){
  // Dasbor dan notifikasi memakai penyesuaian yang sama; yang terbaru (HP mana pun) yang dipakai.
  if(!n) return;
  SHARED = !!n.shared;
  if(!SHARED){ renderCal(); return; }
  const srv = n.offset, lt = OFF ? OFF.t : (Number(ls("caloff_t_"+sym))||0);
  if(srv && srv.t > lt){
    if(srv.v == null){ if(OFF){ OFF = null; ls("cal_"+sym,""); ls("caloff_t_"+sym, String(srv.t)); repaint(); } }
    else if(!OFF || OFF.v !== srv.v){ OFF = {v:srv.v, t:srv.t, age:0, src:"server"}; ls("cal_"+sym, JSON.stringify(OFF)); repaint(); }
  } else if(OFF && (!srv || srv.t < OFF.t || srv.v !== OFF.v)){ saveOffServer(sym, OFF); }
  else renderCal();
}
function repaint(){
  if(last && last.signal){ render(last); renderHistory(last.signal); }
  renderCal();
}
async function calibrate(){
  const raw = $("cal").value;
  if(!raw.trim()) return;
  const say = html => { calMsg = html; renderCal(); };
  say('<p class="note">Mengambil harga M1 terbaru…</p>');
  try{
    const q = await (await fetch(`/api/quote?symbol=${cur}`,{cache:"no-store"})).json();
    if(!q.price){ say(`<p class="warn">${esc(q.message||"Harga M1 belum bisa diambil.")}</p>`); return; }
    if(q.age_seconds > 1800){ say(`<p class="warn">Harga di aplikasi tertinggal ${Math.round(q.age_seconds/60)} menit, kemungkinan pasar sedang tutup. Coba lagi saat pasar buka.</p>`); return; }
    const exact = $("calexact") && $("calexact").checked && hintQ && hintQ.closed_price != null && hintQ.source === q.source;
    const refPrice = exact ? hintQ.closed_price : q.price;
    const p = parsePrice(raw, refPrice);
    if(p == null){ say('<p class="warn">Angka belum terbaca. Contoh: 29011.91</p>'); return; }
    const d = p - refPrice, pct = Math.abs(d/refPrice)*100;
    if(pct > 2){ say(`<p class="warn">Selisih ${pct.toFixed(1)}% terlalu besar. Kemungkinan instrumennya berbeda (mis. sumber data memakai ETF atau futures), jadi penyesuaian tidak diterapkan. Cek kolom Sumber di bagian bawah.</p>`); return; }
    OFF = exact ? {v: Math.round(d*100)/100, t: Date.now(), age: 0, src: q.source, price: refPrice, pt: hintQ.closed_time, exact: true}
                : {v: Math.round(d*100)/100, t: Date.now(), age: q.age_seconds, src: q.source, price: q.price, pt: q.price_time || q.time};
    $("calhint").innerHTML = "";
    ls("cal_"+cur, JSON.stringify(OFF)); saveOffServer(cur, OFF);
    $("cal").value = ""; calMsg = "";
    repaint();
  }catch(e){ say('<p class="warn">Tidak bisa menghubungi server.</p>'); }
}
const wibClock = iso => new Date(iso).toLocaleTimeString("id-ID",{timeZone:"Asia/Jakarta",hour:"2-digit",minute:"2-digit",hour12:false}).replace(".",":");
let hintQ = null;
async function calHint(){
  // Data tertunda (Yahoo NQ=F ~10 menit): beri tahu jam pembanding agar pengguna bisa mengetik close candle MT5 di jam yang sama.
  const box = $("calhint"); if(!box || cur==="NEWS" || NATIVE()){ if(box) box.innerHTML = ""; return; }
  try{
    const q = await (await fetch(`/api/quote?symbol=${cur}`,{cache:"no-store"})).json();
    if(!q.price || !(q.age_seconds > 120) || q.age_seconds > 1800){ box.innerHTML = ""; return; }
    if(q.closed_price == null){ box.innerHTML = ""; return; }
    hintQ = q;
    const ct = q.closed_time, bo = q.broker_utc_offset ?? 2;
    const mt5 = new Date(new Date(ct).getTime() + bo*3600000).toISOString().slice(11,16);
    box.innerHTML = `<p class="note">Data ${esc(cur)} di aplikasi tertinggal sekitar ${Math.round(q.age_seconds/60)} menit.
      <b>Supaya tepat:</b> di chart M1 MT5, cari candle yang jamnya <b>${mt5}</b> (jam server MT5, sama dengan ${wibClock(ct)} WIB),
      ketik harga <i>close</i>-nya di atas, centang kotak di bawah, lalu tekan Samakan.</p>
      <label class="note" style="display:flex;gap:8px;align-items:center;margin:4px 0 8px"><input type="checkbox" id="calexact" style="width:18px;height:18px">
      Angka yang saya ketik adalah close candle MT5 jam ${mt5}</label>
      <p class="note" style="opacity:.8">Tanpa centang, angka dianggap harga MT5 sekarang (hasil perkiraan, bisa meleset sebesar gerak harga ${Math.round(q.age_seconds/60)} menit).</p>`;
  }catch(e){ box.innerHTML = ""; }
}
$("cal").addEventListener("focus", calHint);
$("calbtn").addEventListener("click", calibrate);
$("cal").addEventListener("keydown", e=>{ if(e.key==="Enter") calibrate(); });

let newsId = null, newsDelay = 20000, newsData = null;
const WIB = {timeZone:"Asia/Jakarta"};
const wibFull = iso => new Date(iso).toLocaleString("id-ID",{...WIB,weekday:"long",day:"numeric",month:"short",hour:"2-digit",minute:"2-digit",hour12:false}).replace(".",":")+" WIB";
const wibShort = iso => new Date(iso).toLocaleString("id-ID",{...WIB,day:"numeric",month:"short",hour:"2-digit",minute:"2-digit",hour12:false}).replace(".",":");
const utcTxt = iso => iso.slice(5,16).replace("T"," ")+" UTC";
const sgn = x => x==null ? "–" : (x>0?"+":"")+fmt(x);
const STATUS = {PRA:"SEBELUM RILIS", RILIS:"SEDANG RILIS", PASCA:"SETELAH RILIS", SELESAI:"SELESAI"};

function countdownText(iso){
  const s = Math.round((new Date(iso) - Date.now())/1000);
  if(s > 0){ const d=Math.floor(s/86400), h=Math.floor(s%86400/3600), m=Math.floor(s%3600/60), x=s%60;
    return (d?d+" hari ":"")+String(h).padStart(2,"0")+":"+String(m).padStart(2,"0")+":"+String(x).padStart(2,"0"); }
  const m = Math.floor(-s/60); return "rilis "+m+" menit lalu";
}
setInterval(()=>{ const e=$("cd"); if(e && e.dataset.t0) e.textContent = countdownText(e.dataset.t0); }, 1000);

const NW = id => { try{ return JSON.parse(ls("nw_"+id)||"null") || {}; }catch(e){ return {}; } };
const factorsHtml = fx => (fx&&fx.length) ? `<ul class="fac">${fx.map(x=>`<li><b class="${x.value>0.01?"BUY":x.value<-0.01?"SELL":"WAIT"}">${esc(x.name)} ${x.value>0?"+":""}${Number(x.value).toFixed(2)}</b> <span style="color:var(--mute)">(${x.additive?"penyesuaian":"bobot"} ${Math.round(x.weight*100)}%)</span><br><span style="color:var(--mute)">${esc(x.note)}</span></li>`).join("")}</ul>` : "";
const HOW = `<details class="how"><summary>Cara membaca angka berita (seperti di Forex Factory)</summary><ol>
  <li>Buka kalender Forex Factory, cari berita <b>USD</b> berfolder merah (dampak tinggi). Ada tiga angka: <b>Previous</b> (sebelumnya), <b>Forecast</b> (perkiraan pasar), <b>Actual</b> (hasil rilis).</li>
  <li>Yang menggerakkan harga adalah <b>kejutan</b>: Actual dibanding <b>Forecast</b>, bukan dibanding Previous. Forecast sudah masuk harga sebelum rilis.</li>
  <li>Aturan emas (XAUUSD): Actual <b>di atas</b> Forecast (inflasi, pekerjaan, atau suku bunga lebih tinggi) → dolar menguat → emas cenderung <b>turun (SELL)</b>. Actual <b>di bawah</b> Forecast → dolar melemah → emas cenderung <b>naik (BUY)</b>. Sama persis → ikuti reaksi harga.</li>
  <li>Besar kejutan: CPI/PPI/PCE dihitung per 0,1 poin persen, Retail Sales per 0,3 poin persen, NFP per 50 ribu pekerjaan, suku bunga per 0,25. Ini aturan praktis, bisa diubah di news.py.</li>
  <li>Lima menit pertama setelah rilis spread lebar dan harga acak: jangan entry dulu. Setelah itu, <b>harga adalah hakim terakhir</b>: bila angka bilang SELL tetapi harga naik kuat, ikuti harga.</li>
  <li>Contoh dari video referensi: Core CPI 0,3% (Forecast 0,2%) membuat emas turun sekitar 600 pip. Itu satu contoh, bukan jaminan.</li>
  <li>Sebelum rilis, Forecast dan Previous terisi otomatis dari Forex Factory bila terbaca. <b>Actual</b> ketik sendiri tepat setelah rilis (feed gratis tidak memuatnya), lalu tekan Hitung.</li></ol></details>`;

const CALACT = () => { try{ return JSON.parse(ls("calact")||"{}") || {}; }catch(e){ return {}; } };
function calCardHtml(c){
  if(!c) return "";
  const evs = c.events || [], act = CALACT();
  const gd = (c.guard||[]).map(g=>`<div class="guard" style="margin-bottom:8px">⚠ ${esc(g.text)}</div>`).join("");
  const feedWarn = c.feed && !c.feed.ok ? `<p class="note">Kalender Forex Factory belum terbaca (${esc(c.feed.error||"tidak ada respons")}). Yang tampil: radar bawaan dan catatan manual.</p>` : "";
  if(!evs.length) return `<section class="card" id="calcard"><h2>Kalender high-impact · XAUUSD</h2>${gd}${feedWarn}<p class="note">Tidak ada berita high-impact dalam 8 hari ke depan.</p></section>`;
  const dk = iso => new Date(iso).toLocaleDateString("id-ID",{...WIB,weekday:"long",day:"numeric",month:"short"});
  const today = dk(new Date().toISOString()), tom = dk(new Date(Date.now()+864e5).toISOString());
  let html = "", lastDay = "", lastSlot = "";
  evs.forEach(e=>{
    const d = dk(e.t0);
    if(d !== lastDay){ html += `<div class="calday">${d===today?"Hari ini · ":d===tom?"Besok · ":""}${esc(d)}</div>`; lastDay = d; lastSlot = ""; }
    if(e.slot !== lastSlot){ html += `<div class="calslot"><b>${esc(wibShort(e.slot).split(" ").pop())} WIB</b><span class="pill ${e.status}">${STATUS[e.status]}</span><small data-cd="${esc(e.slot)}">${esc(countdownText(e.slot))}</small></div>`; lastSlot = e.slot; }
    const r = e.reading || {}, typed = act[e.id] || "";
    const canType = e.sign != null && e.forecast && !e.actual;
    const inp = canType ? `<input class="cain" data-id="${esc(e.id)}" value="${esc(typed)}" inputmode="decimal" autocomplete="off" placeholder="Actual" aria-label="Actual ${esc(e.title)}">` : "";
    const lean = r.gold ? `<b class="${r.gold}">Emas: ${r.gold}</b> · ` : "";
    html += `<div class="calrow"><span class="cur">${esc(e.currency)}</span><div class="cb"><b>${esc(e.title)}</b> <small>${esc(e.category)}${e.impact!=="high"?" · sedang":""}${e.source==="feed"?"":" · "+esc(e.source)}${e.relevance==="langsung"?"":" · dampak tidak langsung"}</small>
      <div><small>Perkiraan ${esc(e.forecast||"–")} · Sebelumnya ${esc(e.previous||"–")} · Actual ${e.actual?`<b style="color:var(--text)">${esc(e.actual)}</b>`:(inp||"–")}</small></div>
      ${r.text?`<div class="rd"><small>${lean}${esc(r.text)}</small></div>`:""}</div></div>`;
  });
  return `<section class="card" id="calcard"><h2>Kalender high-impact · ${c.currencies==="ALL"?"semua mata uang":esc((c.currencies||["USD"]).join("/"))+" (berdampak ke XAUUSD)"}</h2>${gd}${feedWarn}
    <p class="note">Dari kalender Forex Factory (pekan ini dan pekan depan), jam WIB. Berita USD yang sama dengan radar di atas (NFP, CPI AS, FOMC, dst.) tidak diulang. Bila Actual belum terbaca otomatis, ketik di kolom Actual (tekan Enter) untuk melihat pembacaan kejutan.</p>${html}
    <p class="note" style="margin-top:10px">Lapisan ini <b>tidak memberi sinyal Entry/SL/TP</b>: untuk berita-berita ini belum ada riwayat reaksi harga di aplikasi. Isinya: hitung mundur, angka, pembacaan kejutan, notifikasi, dan peringatan "hindari entry baru" di sekitar jam rilis. Arah untuk emas hanya untuk berita USD. Berita mata uang lain tidak ditampilkan karena dampaknya ke emas tidak langsung (tambahkan lewat NEWS_CAL_CURRENCIES).</p></section>`;
}
setInterval(()=>{ document.querySelectorAll("[data-cd]").forEach(e=>{ e.textContent = countdownText(e.dataset.cd); }); }, 1000);

function renderNews(j){
  const v = $("newsview");
  if(!j.focus){ v.innerHTML = `<div class="card error">${esc(j.error||"Data berita belum tersedia.")}</div>`; return; }
  const f = j.focus, s = f.signal || {}, st = f.study || {n:0}, pr = f.progress || {};
  const offX = loadOff("XAUUSD"), px = x => x==null ? "–" : fmtP(offX ? x + offX.v : x);
  const evs = j.events.map(e=>`<button class="ev ${e.status} ${e.id===f.id?"sel":""}" data-id="${esc(e.id)}">${esc(e.short)}${e.confirmed?"":" ≈"}<small>${esc(wibShort(e.t0))} · ${STATUS[e.status]||""}</small></button>`).join("");
  const dirCls = s.direction || "WAIT";
  let dirTxt = s.direction==="WAIT"||!s.direction ? "TUNGGU" : s.direction;
  if(dirTxt==="TUNGGU" && s.lean) dirTxt = `TUNGGU 5 menit · arah awal ${s.lean}`;
  if(s.now_window && (s.direction==="BUY"||s.direction==="SELL")) dirTxt = s.direction + " NOW";
  if(s.kind==="PRA" && s.lock_at && !s.locked) dirTxt = `belum dikunci (dikunci ${wibShort(s.lock_at).split(" ").pop()} WIB)`;
  if(s.locked && (s.direction==="BUY"||s.direction==="SELL")) dirTxt = s.direction + " · TERKUNCI";
  const title = {PRA:"Arah news", RILIS:"Sedang rilis", PASCA:"Sinyal setelah rilis", SELESAI:"Berita selesai"}[s.kind||f.status] || "Sinyal";
  const lv = s.levels ? `<div class="mini"><div><small>Entry</small><b>${px(s.levels.entry)}</b></div><div><small>Stop loss</small><b class="sl">${px(s.levels.stop_loss)}</b></div>
      <div><small>TP1</small><b class="tp">${px(s.levels.tp1)}</b></div><div><small>TP2</small><b class="tp">${px(s.levels.tp2)}</b></div></div>
      <p class="note" style="margin-top:6px">Jarak risiko ${fmt(s.levels.risk_points)} poin${s.levels.rr1!=null?` · TP1:SL = ${fmt(s.levels.rr1)}`:""}. Saat rilis, spread melebar dan slippage bisa membuat SL tereksekusi lebih jauh.</p>` : "";
  const sd = s.straddle ? `<div class="mini"><div><small>Buy hanya bila M5 close di atas</small><b>${px(s.straddle.buy_above)}</b></div><div><small>Sell hanya bila M5 close di bawah</small><b>${px(s.straddle.sell_below)}</b></div></div>
      <p class="note" style="margin-top:6px">${esc(s.straddle.note)} Gerak 60 menit yang biasa: ±${fmt(s.straddle.typical_move_60m)} poin.</p>` : "";
  const ld = f.locked_dir;
  const lockedAfter = (ld && (ld.direction==="BUY"||ld.direction==="SELL") && s.kind!=="PRA") ? `<p class="note" style="margin:8px 0"><b>Arah news yang dikunci sebelum rilis: <span class="${esc(ld.direction)}">${esc(ld.direction)}</span></b> (${esc((ld.strength||"").toLowerCase())}, bukti ${ld.confidence}%). Tidak berubah setelah rilis; hasilnya dinilai di riwayat di bawah.${f.verdict?`<br><b>${esc(f.verdict.text)}</b>`:""}</p>` : "";
  const reasons = (s.reasons||[]).map(r=>`<li>${esc(r)}</li>`).join("") ;
  const fomc = f.type.startsWith("FOMC") ? `<p class="note" style="margin-top:10px"><b>FOMC punya dua sesi:</b> keputusan suku bunga pukul ${esc(wibShort(j.events.find(e=>e.type==="FOMC"&&e.date===f.date)?.t0 || f.t0).split(" ").pop())} WIB, lalu konferensi pers 30 menit sesudahnya. Konferensi pers sering membalik arah reaksi pertama, jadi dipelajari terpisah.</p>` : "";
  let stats = "";
  if(st.n){
    const u = st.up60, rows = st.rows.slice(0,12).map(r=>`<tr><td>${esc(r.date.slice(2))}</td><td>${sgn(r.r5)}</td><td>${sgn(r.r15)}</td><td>${sgn(r.r60)}</td><td>${fmt(r.up60+r.dn60)}</td></tr>`).join("");
    stats = `<p class="statline">${st.n} kejadian terakhir. Harga naik di menit ke-60: ${u.k} dari ${u.n} (${Math.round(u.rate*100)}%, rentang 95%: ${Math.round(u.lo*100)}–${Math.round(u.hi*100)}%).
      Gerak 15 menit yang biasa: ${fmt(st.med_abs_r15)} poin, rentang 60 menit: ${fmt(st.med_range60)} poin.
      ${st.cont.n?`Reaksi besar lanjut searah: ${st.cont.k} dari ${st.cont.n}. `:""}${st.fade5.n?`Arah 5 menit pertama berbalik di menit ke-60: ${st.fade5.k} dari ${st.fade5.n}.`:""}
      ${st.enough?"":`<br><b style="color:var(--wait)">Sampel kecil (${st.n} kejadian): pengaruh riwayat pada sinyal ditahan, bukti masih lemah.</b>`}</p>
      <table class="hist"><thead><tr><th>Tanggal</th><th>5m</th><th>15m</th><th>60m</th><th>Rentang</th></tr></thead><tbody>${rows}</tbody></table>
      <p class="note" style="margin-top:6px">Angka dalam poin XAUUSD dari harga tepat sebelum rilis.</p>`;
  }
  const prog = (pr.total && pr.done < pr.total) ? `<p class="note">Mengambil riwayat harga: ${pr.done} dari ${pr.total}${pr.wait_seconds?` (menunggu kuota per menit ±${pr.wait_seconds} detik)`:""}…${pr.error?`<br><span style="color:var(--sell)">${esc(pr.error)}</span>`:""}</p>
      <div class="bar"><div style="width:${Math.round(pr.done/pr.total*100)}%"></div></div>` : "";
  const mi = f.market_impact || {};
  const miItem = x => `<div class="mini"><div><small>Bias makro</small><b class="${x.macro_bias||"WAIT"}">${esc(x.macro_bias||"WAIT")}</b></div><div><small>Tren H1</small><b>${esc(x.trend_h1||"UNKNOWN")}</b></div><div><small>Hasil NEWS</small><b class="${x.direction||"WAIT"}">${esc(x.direction||"WAIT")}</b></div><div><small>Kejutan</small><b>${esc(x.strength||"–")}</b></div></div><p class="note">${esc(x.reason||"")}</p>`;
  const impactCard = mi.nasdaq && mi.xauusd ? `<section class="card"><h2>Dampak NEWS lintas instrumen</h2><p class="note">Mesin aturan transparan · bukan prediksi AI</p><h3 style="margin-top:12px">NASDAQ</h3>${miItem(mi.nasdaq)}<h3 style="margin-top:14px">XAUUSD</h3>${miItem(mi.xauusd)}<p class="note" style="margin-top:8px">${esc(mi.disclaimer||"")}</p></section>` : "";
  const inp = f.inputs || {}, sur = f.surprise;
  const man = NW(f.id);
  const nv = k => esc(man[k] != null && man[k] !== "" ? man[k] : (inp[k] || ""));
  const numcard = inp.supported ? `<section class="card" id="numcard"><h2>Angka berita · ${esc(inp.metric||"")}</h2>
      <p class="note">Forecast dan Previous terisi otomatis dari kalender Forex Factory bila terbaca. Ketik <b>Actual</b> tepat setelah rilis (lihat Forex Factory), lalu tekan Hitung. Boleh isi manual semuanya, contoh 0.3% atau 145K.</p>
      <div class="nin"><label>Forecast<input id="nf" inputmode="decimal" autocomplete="off" value="${nv("forecast")}" placeholder="mis. 0.2%"></label>
        <label>Previous<input id="np" inputmode="decimal" autocomplete="off" value="${nv("previous")}" placeholder="mis. 0.3%"></label>
        <label>Actual<input id="na" inputmode="decimal" autocomplete="off" value="${nv("actual")}" placeholder="setelah rilis"></label></div>
      <button class="nbtn" id="nbtn" type="button">Hitung</button>
      ${sur&&sur.text?`<div class="sur">${esc(sur.text)}</div>`:`<p class="note" style="margin-top:8px">Isi Forecast dan Previous (atau Actual) untuk membaca kejutan angka.</p>`}
      <p class="note" style="margin-top:6px">Sumber angka: ${esc(inp.source||"belum ada")}.${inp.feed_error?` Kalender Forex Factory belum terbaca (${esc(inp.feed_error)}); isi manual.`:""}</p></section>` : "";
  const L = j.signal_log, BK = (L && L.by_kind) || {};
  const RES = {BENAR:["BENAR ✓","tp"], SALAH:["SALAH ✗","sl"], NETRAL:["NETRAL","WAIT"], "TIDAK TERUKUR":["tidak terukur","WAIT"]};
  const logRows = ((L && L.entries) || []).map(x=>{ const r = x.result ? RES[x.result]||[x.result,"WAIT"] : ["BERJALAN","WAIT"];
    return `<tr><td>${esc(wibShort(x.issued))}</td><td>${esc(x.short)}<br><small>${x.kind==="BIAS"?"arah news (terkunci)":x.kind==="PRA"?"sinyal pra-news":"sinyal entry"}</small></td><td class="${esc(x.direction)}">${esc(x.direction)}</td><td>${px(x.entry)}</td>
      <td class="${r[1]}"><b>${esc(r[0])}</b>${x.why?`<br><small>${esc(x.why)}${x.move!=null?` · ${x.move>0?"+":""}${fmt(x.move)} poin`:""}</small>`:""}</td></tr>`; }).join("");
  const sline = (name, t) => t && t.total ? `<b>${name}:</b> ${t.resolved ? `<b class="tp">${t.benar} benar</b>, <b class="sl">${t.salah} salah</b> (akurasi ${t.acc}%)` : "belum ada yang selesai dinilai"}${t.netral?`, ${t.netral} netral`:""}${t.berjalan?`, ${t.berjalan} berjalan`:""}. ` : "";
  const logSummary = sline("Sinyal pra-news", BK.PRA) + sline("Sinyal entry (setelah rilis)", BK.ENTRY) + sline("Arah news (terkunci)", BK.BIAS);
  const logCard = `<section class="card"><h2>Riwayat sinyal news</h2>
    <p class="note">${logSummary || "Belum ada sinyal news yang diterbitkan sejak pencatatan ini aktif."}
      Sinyal berlevel: benar = TP1 tersentuh lebih dulu, salah = SL lebih dulu (sinyal pra-news dinilai sampai 60 menit setelah rilis, sinyal setelah rilis 60 menit sejak terbit). Arah news terkunci: benar bila 30 menit sejak rilis harga searah arah itu (tanpa level).</p>
    ${logRows ? `<table class="hist"><thead><tr><th>Terbit (WIB)</th><th>Berita</th><th>Arah</th><th>Entry</th><th>Hasil</th></tr></thead><tbody>${logRows}</tbody></table>` : ""}</section>`;
  const AN = f.analysis;
  const anList = AN ? AN.checklist.map(c=>`<li>${c.ok?"✅":"▫️"} <b>${esc(c.label)}</b>: ${esc(c.detail)}</li>`).join("") : "";
  const anAsp = AN ? AN.aspects.map(a=>`<tr><td>${esc(a.label)}</td><td class="${a.vote==null||a.vote_name==="netral"?"WAIT":esc(a.vote_name)}">${a.vote==null?"–":`${esc(a.vote_name)} (${a.vote>0?"+":""}${fmt(a.vote)})`}</td><td><small>${esc(a.note||"")}</small></td></tr>`).join("") : "";
  const anHl = AN ? AN.headlines.map(h=>`<li>${h.link?`<a href="${esc(h.link)}" target="_blank" rel="noopener noreferrer">${esc(h.title)}</a>`:esc(h.title)} <small>${esc(h.source||"")}${h.ts?` · ${esc(wibShort(new Date(h.ts*1000).toISOString()))}`:""}</small></li>`).join("") : "";
  const FU = AN && AN.fusion;
  const anCard = AN ? `<section class="card"><h2>Analisis lengkap sebelum sinyal</h2>
    <ul style="list-style:none;padding:0;margin:6px 0;font-size:14px;line-height:1.7">${anList}</ul>
    <p class="note">Bias gabungan: <b class="${FU.bias}">${FU.bias==="WAIT"?"BELUM ADA":esc(FU.bias)+" "+FU.confidence+"%"}</b> · ${FU.available} aspek terkumpul${FU.score!=null?` · skor ${FU.score>0?"+":""}${fmt(FU.score)}`:""}. ${FU.reasons.map(esc).join(" ")}</p>
    <table class="hist"><thead><tr><th>Aspek</th><th>Suara</th><th>Dasar</th></tr></thead><tbody>${anAsp}</tbody></table>
    ${AN.ai && AN.ai.ok ? `<p class="note"><b>Analisis AI (${esc(AN.ai.model||"")}):</b> ${esc(AN.ai.summary)}${AN.ai.risks&&AN.ai.risks.length?` Risiko: ${AN.ai.risks.map(esc).join("; ")}.`:""}</p>` : ""}
    ${anHl ? `<p class="note" style="margin-bottom:2px"><b>Berita terkini</b> (judul dari RSS, bukan ringkasan isi):</p><ul class="note" style="margin-top:2px;padding-left:18px">${anHl}</ul>` : ""}
    ${AN.notes && AN.notes.length ? `<p class="note">${AN.notes.map(esc).join(" ")}</p>` : ""}
    <p class="note">Bias ini informatif dan dicatat di riwayat untuk diukur akurasinya. Sinyal entry hanya keluar bila minimal 3 aspek terkumpul dan analisis lengkap tidak berlawanan kuat. Bukan saran investasi.</p></section>` : "";
  v.innerHTML = `
    <div class="evs">${evs}</div>
    ${calCardHtml(j.calendar)}
    <section class="card">
      <div class="top"><div><h1 style="font-size:19px">${esc(f.label)}</h1><div class="sub">${esc(wibFull(f.t0))}<br>${esc(utcTxt(f.t0))}${f.confirmed?"":" · tanggal perkiraan"}</div></div><span class="pill ${f.status}">${STATUS[f.status]}</span></div>
      <div class="cd" id="cd" data-t0="${esc(f.t0)}">${esc(countdownText(f.t0))}</div>
      <div class="sub">XAUUSD ${f.live_price!=null?`<b style="color:var(--text)">${px(f.live_price)}</b>`:"(harga belum tersedia)"}${f.h1_label?` · tren H1: ${esc(f.h1_label)}`:""}${offX?` · disesuaikan ke broker (${sgn(offX.v)})`:""}</div>
      <div class="sigbox"><div class="dir ${dirCls}">${esc(title)}: ${esc(dirTxt)}${s.strength?` (${esc(s.strength)})`:""}${s.confidence?` · kekuatan bukti ${s.confidence}%`:""}</div><ul>${reasons}</ul>${lockedAfter}${factorsHtml(s.factors)}${lv}${sd}
        <p class="note" style="margin-top:8px">Kekuatan bukti = seberapa selaras faktor-faktor di atas, <b>bukan peluang menang</b>.</p></div>
      ${fomc}
    </section>
    ${numcard}
    ${impactCard}
    ${anCard}
    ${logCard}
    <section class="card"><h2>Riwayat reaksi XAUUSD pada berita ini</h2>${prog}${stats || (prog?"":'<p class="note">Belum ada data riwayat.</p>')}</section>
    <section class="card">${HOW}</section>
    <p class="note">Jadwal radar: Federal Reserve (FOMC), BLS (NFP, CPI, PPI), BEA (PCE), Census (Retail Sales). Kalender high-impact: Forex Factory. Tanda ≈ = tanggal perkiraan. Harga: ${esc(j.source||"–")}.
      Sinyal XAUUSD lama tetap dihitung dari tren H1, riwayat reaksi, angka berita, dan reaksi harga. Panel lintas instrumen adalah konteks tambahan NEWS. Itu kecenderungan, bukan prediksi. Rilis berita adalah momen paling berisiko: spread melebar, slippage besar. Uji di akun demo dulu.</p>`;
  v.querySelectorAll(".ev").forEach(b=>b.addEventListener("click",()=>{ newsId = b.dataset.id; loadNews(); }));
  v.querySelectorAll(".cain").forEach(i=>i.addEventListener("keydown",ev=>{
    if(ev.key!=="Enter") return;
    const m = CALACT(), val = i.value.trim();
    if(val) m[i.dataset.id] = val; else delete m[i.dataset.id];
    ls("calact", Object.keys(m).length ? JSON.stringify(m) : "");
    i.blur(); loadNews(true);
  }));
  const nb = $("nbtn");
  if(nb) nb.addEventListener("click",()=>{
    ls("nw_"+f.id, JSON.stringify({forecast:$("nf").value.trim(), previous:$("np").value.trim(), actual:$("na").value.trim()}));
    loadNews(true);
  });
  $("src").textContent = "Sumber harga: " + (j.source||"–");
}
async function loadNews(force){
  const my = seq;
  const ae = document.activeElement;
  if(!force && ae && ae.closest && (ae.closest("#numcard") || ae.closest("#calcard"))) return;      // jangan ganggu saat mengetik angka
  try{
    const key = newsId || (newsData && newsData.focus && newsData.focus.id);
    const m = key ? NW(key) : {};
    const q = new URLSearchParams();
    if(newsId) q.set("id", newsId);
    if(m.forecast) q.set("f", m.forecast); if(m.previous) q.set("p", m.previous); if(m.actual) q.set("a", m.actual);
    const ca = CALACT(); Object.keys(ca).slice(0,30).forEach(k=>q.append("ca", k+":"+ca[k]));
    const r = await fetch("/api/news"+(q.toString()?"?"+q.toString():""),{cache:"no-store"}); const j = await r.json();
    if(my!==seq || cur!=="NEWS") return;
    newsData = j; $("err").hidden = true; renderNews(j);
    loadMom(my);
    const pr = j.focus && j.focus.progress;
    newsDelay = pr && pr.total && pr.done < pr.total ? (pr.wait_seconds ? Math.min(pr.wait_seconds+2,40)*1000 : 3000) : 30000;
    $("dot").className = "dot"; $("stat").textContent = "diperbarui " + new Date().toLocaleTimeString("id-ID",{...WIB,hour:"2-digit",minute:"2-digit",hour12:false}).replace(".",":") + " WIB";
  }catch(e){ if(my===seq){ $("err").hidden=false; $("err").textContent="Tidak bisa menghubungi server aplikasi."; newsDelay = 10000; } }
}

function switchView(sym, tf){
  document.body.classList.toggle("onnews", sym==="NEWS");
  document.body.classList.toggle("onm1", sym!=="NEWS" && tf==="M1");
  cur = sym; curTF = tf; seq++; last = null; lastConfirm = null; OFF = loadOff(sym); calMsg = ""; renderCal();
  $("bp").value = ls("bp_"+sym); $("sp").value = ls("sp_"+sym); $("brokercard").hidden = true;
  history.replaceState(null,"","#"+sym.toLowerCase()+"-"+tf.toLowerCase());
  document.querySelectorAll(".tab").forEach(b=>b.setAttribute("aria-selected", b.dataset.sym===sym));
  document.querySelectorAll(".tf").forEach(b=>b.setAttribute("aria-selected", b.dataset.tf===tf));
  $("main").innerHTML = '<div class="empty" id="loading">Mengambil data pasar…</div>'; $("m1view").innerHTML = tf==="M1" ? '<div class="card empty">Mengambil data M1…</div>' : "";
  ["sumcard","indcard","histcard"].forEach(i=>$(i).hidden=true);
  $("err").hidden = true; $("src").textContent = ""; $("stat").textContent = "menghubungkan…";
  if(sym==="NEWS"){ history.replaceState(null,"","#news"); seq++; $("newsview").innerHTML = '<div class="card empty">Mengambil jadwal dan riwayat berita…</div>'; loadNews(); return; }
  load();
}
document.querySelectorAll(".tab").forEach(b=>b.addEventListener("click",()=>switchView(b.dataset.sym, curTF)));
document.querySelectorAll(".tf").forEach(b=>b.addEventListener("click",()=>switchView(cur, b.dataset.tf)));

function tick(){
  if(!last) return;
  const dot=$("dot"), age = last.updated_at ? Math.round((new Date(last.now) - new Date(last.updated_at))/60000 + (Date.now()-lastFetch)/60000) : null;
  const every = Math.max(1, Math.round((last.update_seconds||900)/60)), stale = age!=null && age > every*3 + 2;
  dot.className = "dot" + (last.error ? " err" : stale ? " stale" : "");
  $("stat").textContent = age==null ? "menunggu data pertama" :
    `diperbarui ${age<1?"baru saja":age+" menit lalu"} · otomatis tiap ${every} menit` + (stale?" · data mungkin basi":"")
    + (last.notify && last.notify.channels.length ? " · notifikasi " + last.notify.channels.join("+") + (last.notify.last_cron ? (()=>{ const m = Math.round((Date.now()-new Date(last.notify.last_cron))/60000); return m>10 ? ` (penjadwal terakhir ${m} menit lalu, cek cron-job.org)` : " aktif"; })() : " (belum ada penjadwal)") : "");
}

let lastFetch = Date.now();
function renderHistory(sig){
  const tr = sig && sig.tracking, A = activeOf(sig);
  const rows = [];
  if(A) rows.push({time:A.time, direction:A.direction, entry:A.levels.entry, outcome:"ACTIVE", tp_hit:A.tp_hit});
  if(tr) rows.push(...tr.recent);
  const st = tr && tr.stats;
  $("histcard").hidden = !rows.length && !(st && st.total);
  $("stats").textContent = !st ? "" : st.total === 0 ? "Belum ada sinyal yang selesai pada data ini." :
    `Dalam data ±${st.days} hari (${st.total} sinyal selesai): ${st.sl_first} kena SL sebelum TP1 (${Math.round(st.sl_first/st.total*100)}%), ${st.tp1plus} mencapai TP1 atau lebih (${st.tp3} sampai TP3), ${st.no_result} tanpa hasil (kedaluwarsa atau berbalik). Setelah SL, sinyal arah sama diblokir ${st.cooldown_bars} candle. Ini hasil data lalu, bukan jaminan ke depan.`;
  $("hist").innerHTML = rows.slice(0,10).map(x=>`<tr><td>${esc(x.time.slice(5,16).replace("T"," "))}</td><td class="${x.direction}">${x.direction}</td><td>${fp(x.entry)}</td><td>${esc(outText(x.outcome,x.tp_hit))}</td></tr>`).join("");
}
function renderM1(s){
  showGuard(s.news_guard);
  $("err").hidden = !s.error;
  if(s.error) $("err").textContent = s.error;
  const f = s.fib;
  const head = `<div class="card"><h2>Fib M1 · ${esc(s.label||s.symbol)}</h2>
    <p class="note">Hanya tampilan: tidak ada sinyal BUY/SELL dan tidak ada notifikasi di M1. Candle M1 berisik, jadi garis cepat berubah; pakai untuk melihat posisi harga terhadap garis Fib, bukan sebagai sinyal masuk.</p>
    ${s.price!=null?`<div class="sub">Harga ${fp(s.price)} · candle tertutup terakhir ${esc((s.candle_time||"").slice(11,16))} UTC${s.market_closed?" · pasar tampaknya tutup":""}</div>`:""}</div>`;
  const body = f && f.direction ? fibBoxes(f) : `<div class="card empty">${s.error?"":"Belum ada kaki Fib yang valid di M1 saat ini."}</div>`;
  $("m1view").innerHTML = head + body;
  $("src").textContent = s.source ? "Sumber: " + s.source : "";
}
// ---- NEWS MOMENTUM (v19.31): hanya tampil di tab NEWS. Rencana BUY/SELL LIMIT setelah gerakan mendadak (eksperimental)
const MOMSTATE = {WAIT_PULLBACK:"Menunggu pullback ke zona entry", IN_ZONE:"Harga di zona entry", DEEP:"Pullback dalam: jangan tambah entry", NO_CONFIRM:"Gerakan besar, belum ada konfirmasi berita", CANCELLED:"Batal: impuls gagal"};
function momCard(sym, r){
  if(!r || !r.impulse || !MOMSTATE[r.state]) return "";
  const offv = loadOff(sym), px = x => x==null ? "–" : fmtP(offv && !r.native ? x + offv.v : x);
  const im = r.impulse, d = r.direction, pd = r.plan_direction || im.direction, lv = r.levels, ev = r.evidence || {};
  const dir = d==="BUY"||d==="SELL";
  const plan = dir && lv ? `<div class="status-box"><b>${pd==="BUY" ? "BUY LIMIT" : "SELL LIMIT"} ${px(lv.entry)}</b> (zona ${px(r.zone[0])}–${px(r.zone[1])})<br>
      SL ${px(lv.stop_loss)} · risiko ${fmt(lv.risk_points)} · ${lv.tp.map((x,i)=>"TP"+(i+1)+" "+px(x)).join(" · ")}<br>
      <span class="mute">Batal bila harga menembus ${px(im.origin)} (awal impuls) atau lewat 90 menit dari puncak. Jangan mengejar harga.</span></div>` : "";
  const why = (r.reasons||[]).map(x=>`<li>${esc(x)}</li>`).join("");
  const warn = (r.warnings||[]).map(x=>`<li style="color:var(--wait)">${esc(x)}</li>`).join("");
  const hl = (r.headlines||[]).slice(0,3).map(h=>`<li>${esc(h.title)} <span class="mute">· ${esc(h.source||"")}</span></li>`).join("");
  return `<section class="card"><h2>News momentum · ${esc(sym)} · eksperimental</h2>
    <div><span class="badge ${dir?d:"WAIT"}">${dir?d:"TUNGGU"}</span> <span class="sub" style="margin-left:10px">${esc(MOMSTATE[r.state])}</span></div>
    <p class="note">Impuls ${esc(im.direction)}: ${fmt(im.leg)} poin (${fmt(im.pct)}%, ${fmt(im.ratio,1)}x ATR M5) dalam ${im.bars*5} menit. Bukti ${ev.n??0}/${ev.of??3}${ev.label?" ("+esc(ev.label)+")":""}.</p>
    ${plan}<ul class="note" style="padding-left:18px;margin:8px 0">${why}${warn}</ul>
    ${hl?`<details><summary class="note">Judul berita terkait</summary><ul class="note" style="padding-left:18px">${hl}</ul></details>`:""}
    <p class="note">Pemicu adalah gerakan harga; berita hanya konfirmasi dan terbit setelah harga bergerak. Belum ada bukti statistik, uji di akun demo dulu. Bukan saran investasi.</p></section>`;
}
async function loadMom(my){
  try{
    const js = await Promise.all(["XAUUSD","NASDAQ"].map(s=>fetch(`/api/momentum?symbol=${s}`,{cache:"no-store"}).then(r=>r.json())));
    if(my!==seq || cur!=="NEWS") return;
    $("momview").innerHTML = js.map(j=>momCard(j.symbol, j.result)).join("");
  }catch(e){ if(my===seq) $("momview").innerHTML = ""; }
}
async function load(){
  if(cur==="NEWS"){ await loadNews(); return; }
  const my = seq, sym = cur, tf = curTF;
  if(tf==="M1"){
    try{
      const r = await fetch(`/api/signal?symbol=${sym}&tf=M1`,{cache:"no-store"}); const j = await r.json();
      if(my!==seq) return;
      last = j; lastFetch = Date.now(); renderM1(j);
      $("dot").className = "dot"; $("stat").textContent = "Fib M1 diperbarui " + new Date().toLocaleTimeString("id-ID",{...WIB,hour:"2-digit",minute:"2-digit",hour12:false}).replace(".",":") + " WIB";
    }catch(e){ $("err").hidden=false; $("err").textContent="Tidak bisa menghubungi server aplikasi."; }
    return;
  }
  try{
    const r = await fetch(`/api/signal?symbol=${sym}&tf=${tf}`,{cache:"no-store"}); const j = await r.json();
    if(my!==seq) return;               // pengguna sudah pindah tab
    last = j; lastFetch = Date.now(); render(last);
    renderHistory(j.signal);
    syncOffset(sym, j.notify);
    loadConfirm(my);
  }catch(e){ $("err").hidden=false; $("err").textContent="Tidak bisa menghubungi server aplikasi."; }
  tick();
}
fetch("/healthz",{cache:"no-store"}).then(r=>r.json()).then(j=>{ if(j&&j.version) $("appver").textContent = j.version; }).catch(()=>{});   // versi diambil dari server, bukan teks tetap
async function cycle(){ await load(); setTimeout(cycle, cur==="NEWS" ? newsDelay : curTF==="M1" ? 20000 : ((last && last.signal) ? 30000 : 5000)); }
document.body.classList.toggle("onnews", cur==="NEWS");
document.body.classList.toggle("onm1", cur!=="NEWS" && curTF==="M1");
document.querySelectorAll(".tab").forEach(b=>b.setAttribute("aria-selected", b.dataset.sym===cur));
document.querySelectorAll(".tf").forEach(b=>b.setAttribute("aria-selected", b.dataset.tf===curTF));
$("bp").value = ls("bp_"+cur); $("sp").value = ls("sp_"+cur);
OFF = loadOff(cur); renderCal();
cycle(); setInterval(tick, 15000);
</script>
</body>
</html>
'''
