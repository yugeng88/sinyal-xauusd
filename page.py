"""Halaman dasbor (otomatis dari index.html). Disematkan agar ikut ter-bundle di hosting serverless."""
HTML = r'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b0906" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#f7f3ea" media="(prefers-color-scheme: light)">
<meta name="color-scheme" content="dark light">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="GEGER">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=19.62">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png?v=19.62">
<link rel="shortcut icon" href="favicon.ico?v=19.62">
<title>GEGER Trading Signal</title>
<style>
/* ---- palet tema v19.51 (tema sinyal; nav bawah gaya CRT): gelap = Emas Klasik, terang = krem-emas; otomatis mengikuti sistem (prefers-color-scheme) ---- */
:root{
  color-scheme:dark;
  --bg:#0b0906; --bg2:#17110a; --panel:#1e170c; --panel2:#2a1f0e; --line:#4a3a1c; --text:#f6efe0; --text2:#e3d8bf; --mute:#a89c82;
  --buy:#4cc38a; --sell:#e5604d; --wait:#f0b43a; --accent:#d9a441; --accent2:#f0c060; --cyan:#f5d58a;
  --ac-a:#b8821f; --ac-b:#e0b34a; --ac-c:#d9a441; --ac-d:#f5d58a; --on-acc:#1a1204; --on-tab:#fff4d6;
  --link:#f0c060; --err-text:#ffd3cc; --guard-text:#f6c453; --pill-pra:#e0b34a; --pill-pra-b:#6b5226;
  --brand-a:#f5d58a; --brand-b:#fff4d6; --brand-c:#e0a93c;
  --ic-gold:#f5b942; --ic-nas:#4aa3ff; --ic-btc:#f7931a; --ic-news:#b58cff;
  --ch-line:#f0c060; --ch-area:#d9a441; --ch-entry:#c9bd9f; --strip:11,9,6;
  --glow:0 0 0 1px rgba(214,172,82,.10),0 10px 30px rgba(0,0,0,.45);
  --k10-60-40:12,56,38;
  --k100-120-255:226,194,129;
  --k100-130-255:226,194,129;
  --k110-140-255:227,197,138;
  --k12-20-52:37,31,20;
  --k120-80-10:120,80,10;
  --k128-150-255:231,205,152;
  --k13-22-51:37,31,20;
  --k14-24-60:43,36,23;
  --k142-155-199:168,156,130;
  --k155-92-255:120,80,20;
  --k18-26-60:46,38,25;
  --k18-31-77:56,46,30;
  --k19-31-74:54,45,29;
  --k20-32-80:59,49,32;
  --k25-45-110:79,66,43;
  --k251-191-36:240,180,58;
  --k255-255-255:255,255,255;
  --k255-84-112:229,96,77;
  --k30-45-100:76,63,41;
  --k34-211-238:214,172,82;
  --k34-224-138:76,195,138;
  --k4-8-24:16,14,9;
  --k40-60-130:60,46,24;
  --k40-8-18:40,14,10;
  --k5-8-22:11,9,6;
  --k52-88-224:211,162,65;
  --k59-92-255:170,120,30;
  --k60-40-8:60,40,8;
  --k60-90-200:208,156,52;
  --k60-90-255:218,178,97;
  --k61-110-255:218,178,98;
  --k7-12-32:23,19,12;
  --k79-140-255:222,185,112;
  --k8-14-38:27,22,14;
  --k80-110-255:222,186,113;
  --k80-14-30:80,24,20;
  --k80-58-8:80,58,8;
  --k88-110-255:223,189,120;
  --k9-15-40:29,24,15;
  --k9-16-44:31,26,17;
  --k90-15-30:90,26,20;
  --k91-123-255:224,190,122;
  --k96-58-200:207,155,51;
  --font:"Inter","Segoe UI",system-ui,-apple-system,Roboto,sans-serif;
}
@media (prefers-color-scheme:light){
:root{
  color-scheme:light;
  --bg:#f7f3ea; --bg2:#efe8d8; --panel:#fffdf8; --panel2:#f4ecda; --line:#dccfae; --text:#1f1a10; --text2:#3d3520; --mute:#6f6652;
  --buy:#0f9d63; --sell:#d23c3c; --wait:#b7791f; --accent:#b8821f; --accent2:#d9a441; --cyan:#e0b34a;
  --ac-a:#e0a92e; --ac-b:#f2c75a; --ac-c:#e6b441; --ac-d:#f7dc8e; --on-acc:#231905; --on-tab:#3a2a08;
  --link:#8a5e0a; --err-text:#8f1d1d; --guard-text:#8a5a05; --pill-pra:#8a5e0a; --pill-pra-b:#d9bf80;
  --brand-a:#8a5e0a; --brand-b:#3a2a08; --brand-c:#b8821f;
  --ic-gold:#b8821f; --ic-nas:#1f78d1; --ic-btc:#d9780a; --ic-news:#7b4fd1;
  --ch-line:#9a6b10; --ch-area:#d9a441; --ch-entry:#7a6f55; --strip:22,17,9;
  --glow:0 0 0 1px rgba(140,105,30,.10),0 8px 24px rgba(90,70,20,.12);
  --k10-60-40:222,246,234;
  --k100-120-255:176,128,32;
  --k100-130-255:176,128,32;
  --k110-140-255:176,128,32;
  --k12-20-52:245,239,225;
  --k120-80-10:255,238,200;
  --k128-150-255:176,128,32;
  --k13-22-51:245,239,225;
  --k14-24-60:255,253,248;
  --k142-155-199:111,102,82;
  --k155-92-255:240,210,150;
  --k18-26-60:255,253,248;
  --k18-31-77:255,253,248;
  --k19-31-74:255,253,248;
  --k20-32-80:255,253,248;
  --k25-45-110:238,230,212;
  --k251-191-36:200,140,30;
  --k255-255-255:60,40,10;
  --k255-84-112:210,60,60;
  --k30-45-100:238,230,212;
  --k34-211-238:240,215,150;
  --k34-224-138:15,157,99;
  --k4-8-24:245,239,225;
  --k40-60-130:214,201,172;
  --k40-8-18:255,238,235;
  --k5-8-22:247,243,234;
  --k52-88-224:176,128,32;
  --k59-92-255:235,190,90;
  --k60-40-8:255,244,214;
  --k60-90-200:176,128,32;
  --k60-90-255:176,128,32;
  --k61-110-255:176,128,32;
  --k7-12-32:245,239,225;
  --k79-140-255:176,128,32;
  --k8-14-38:245,239,225;
  --k80-110-255:176,128,32;
  --k80-14-30:255,228,224;
  --k80-58-8:255,240,205;
  --k88-110-255:176,128,32;
  --k9-15-40:245,239,225;
  --k9-16-44:245,239,225;
  --k90-15-30:255,226,222;
  --k91-123-255:176,128,32;
  --k96-58-200:176,128,32;
}
}
*{box-sizing:border-box;margin:0}
html{scroll-padding-top:calc(150px + env(safe-area-inset-top,0px));-webkit-text-size-adjust:100%}
body{background:var(--bg);color:var(--text);font-family:var(--font);min-height:100vh;
  padding:max(14px,env(safe-area-inset-top)) 16px calc(98px + env(safe-area-inset-bottom,0px));
  display:flex;justify-content:center;
  background-image:radial-gradient(700px 380px at 0% -5%,rgba(var(--k59-92-255),.30),transparent 70%),
                   radial-gradient(640px 420px at 100% 8%,rgba(var(--k155-92-255),.24),transparent 70%),
                   radial-gradient(700px 400px at 50% 110%,rgba(var(--k34-211-238),.10),transparent 70%);
  background-attachment:fixed}
body::before{content:"";position:fixed;top:0;left:0;right:0;height:env(safe-area-inset-top,0px);z-index:60;
  pointer-events:none;background:linear-gradient(180deg,rgba(var(--strip),.96) 65%,rgba(var(--strip),0))}
main{width:100%;max-width:460px;display:grid;grid-template-columns:minmax(0,1fr);gap:14px;align-content:start}
main>*{min-width:0}

/* ---- merek GEGER ---- */
.brand{display:flex;align-items:center;gap:12px;padding:2px 2px 0}
.brand img{width:48px;height:48px;border-radius:13px;display:block;
  box-shadow:0 0 0 1px rgba(var(--k110-140-255),.5),0 0 24px rgba(var(--k79-140-255),.40)}
.brand .bt{display:flex;flex-direction:column;line-height:1.05;min-width:0}
.brand .bt b{font-size:25px;font-weight:900;letter-spacing:2px;
  background:linear-gradient(90deg,var(--brand-a),var(--brand-b) 45%,var(--brand-c));-webkit-background-clip:text;background-clip:text;color:transparent}
.brand .bt span{font-size:10.5px;letter-spacing:3.6px;color:var(--mute);margin-top:4px;font-weight:700}

/* ---- tab instrumen & timeframe (menempel di atas) ---- */
.stick{position:sticky;top:env(safe-area-inset-top,0px);z-index:50;display:grid;gap:10px;
  margin:0 -16px;padding:8px 16px 9px;
  background:linear-gradient(180deg,rgba(var(--k5-8-22),.97),rgba(var(--k5-8-22),.90));
  border-bottom:1px solid rgba(var(--k79-140-255),.14)}
.tabs{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.tab{display:flex;flex-direction:column;align-items:center;gap:5px;
  background:linear-gradient(180deg,rgba(var(--k18-31-77),.78),rgba(var(--k9-16-44),.88));color:var(--mute);
  border:1px solid var(--line);border-radius:14px;padding:9px 2px 8px;
  font:700 11.5px var(--font);letter-spacing:.3px;cursor:pointer;transition:.18s}
.tab .ti{display:block;width:21px;height:21px;line-height:0;opacity:.8}
.tab .ti svg{width:100%;height:100%;display:block}
#tab-XAUUSD .ti{color:var(--ic-gold)} #tab-NASDAQ .ti{color:var(--ic-nas)} #tab-BTCUSD .ti{color:var(--ic-btc)} #tab-NEWS .ti{color:var(--ic-news)}
.tab[aria-selected="true"]{color:var(--on-tab);border-color:rgba(var(--k128-150-255),.95);
  background:linear-gradient(180deg,rgba(var(--k52-88-224),.60),rgba(var(--k96-58-200),.50));
  box-shadow:0 0 0 1px rgba(var(--k128-150-255),.35),0 0 20px rgba(var(--k88-110-255),.50)}
.tab[aria-selected="true"] .ti{opacity:1}
.gayas{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:8px}
.gy{background:transparent;color:var(--mute);border:1px solid var(--line);border-radius:14px;padding:6px 0;font:inherit}
.gy small{display:block;font-size:11px}
.gy[aria-pressed="true"]{color:var(--on-acc);border-color:transparent;background:linear-gradient(90deg,var(--ac-a),var(--ac-b))}
body.onnews .gayas{display:none}
.tfs{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.tf{background:rgba(var(--k13-22-51),.85);color:var(--mute);border:1px solid var(--line);border-radius:999px;padding:8px 0;
  font:700 13px var(--font);cursor:pointer;transition:.18s}
.tf[aria-selected="true"]{color:var(--on-acc);border-color:transparent;background:linear-gradient(90deg,var(--ac-a),var(--ac-b));
  box-shadow:0 0 18px rgba(var(--k61-110-255),.60)}

/* ---- kartu & tipografi ---- */
.card{background:linear-gradient(160deg,rgba(var(--k19-31-74),.84),rgba(var(--k9-15-40),.92));
  border:1px solid rgba(var(--k60-90-200),.32);border-radius:20px;padding:16px;
  box-shadow:var(--glow),inset 0 1px 0 rgba(var(--k255-255-255),.05)}
#main{border-color:rgba(var(--k100-130-255),.48);box-shadow:0 0 30px rgba(var(--k60-90-255),.20),var(--glow),inset 0 1px 0 rgba(var(--k255-255-255),.06)}
.top{display:flex;justify-content:space-between;align-items:flex-start;gap:12px}
.ttl{display:flex;align-items:center;gap:12px;min-width:0}
.sico{flex:0 0 48px;width:48px;height:48px;border-radius:14px;display:grid;place-items:center;
  background:linear-gradient(145deg,rgba(var(--k255-255-255),.10),rgba(var(--k255-255-255),.03));border:1px solid rgba(var(--k255-255-255),.14)}
.sico svg{width:27px;height:27px;display:block}
h1{font-size:22px;font-weight:800;letter-spacing:.3px}
.sub{color:var(--mute);font-size:12.5px;margin-top:4px;line-height:1.4}
.badge{font-weight:800;font-size:13px;letter-spacing:.8px;padding:7px 16px;border-radius:10px;border:1.5px solid currentColor;white-space:nowrap}
.BUY{color:var(--buy)} .SELL{color:var(--sell)} .WAIT{color:var(--wait)} .CLOSED{color:var(--mute)}
.badge.BUY{background:rgba(var(--k34-224-138),.12);box-shadow:0 0 18px rgba(var(--k34-224-138),.30)}
.badge.SELL{background:rgba(var(--k255-84-112),.12);box-shadow:0 0 18px rgba(var(--k255-84-112),.32)}
.badge.WAIT{background:rgba(var(--k251-191-36),.10);box-shadow:0 0 16px rgba(var(--k251-191-36),.24)}
.badge.CLOSED{background:rgba(var(--k142-155-199),.10)}
.price{font-size:40px;font-weight:800;margin-top:12px;font-variant-numeric:tabular-nums;letter-spacing:-.5px;line-height:1.05}
.chart{margin-top:12px;border-radius:14px;background:rgba(var(--k4-8-24),.55);border:1px solid rgba(var(--k60-90-200),.22);padding:6px 4px 2px}
svg{width:100%;height:auto;display:block}
.legend{display:flex;gap:14px;font-size:12px;color:var(--mute);justify-content:center;margin-top:8px;flex-wrap:wrap}
.legend i{display:inline-block;width:14px;height:2px;vertical-align:middle;margin-right:5px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.cell{padding:12px 14px;border:1px solid rgba(var(--k60-90-200),.32);border-radius:14px;
  background:linear-gradient(160deg,rgba(var(--k14-24-60),.88),rgba(var(--k7-12-32),.92))}
.cell:has(b.tp){border-color:rgba(var(--k34-224-138),.38)}
.cell:has(b.sl){border-color:rgba(var(--k255-84-112),.45)}
.cell small{display:block;color:var(--mute);font-size:12px;margin-bottom:4px}
.cell b{font-size:19px;font-variant-numeric:tabular-nums}
.tp{color:var(--buy)} .sl{color:var(--sell)} .rev{color:var(--wait)}
.bar{height:8px;background:rgba(var(--k40-60-130),.45);border-radius:6px;overflow:hidden;margin:8px 0 6px}
.bar>div{height:100%;background:linear-gradient(90deg,var(--ac-a),var(--ac-c) 62%,var(--ac-d));border-radius:6px;transition:width .6s;
  box-shadow:0 0 12px rgba(var(--k100-120-255),.6)}
.row{display:flex;justify-content:space-between;font-size:13px}
.note{color:var(--mute);font-size:12px;line-height:1.5}
h2{font-size:15px;font-weight:700;margin-bottom:10px;display:flex;align-items:center;gap:8px}
h2::before{content:"";flex:0 0 4px;height:15px;border-radius:2px;background:linear-gradient(180deg,var(--accent),var(--accent2))}
h3{font-size:14px}
.summary{font-size:14px;line-height:1.65;color:var(--text2)}
.warn{margin-top:8px;font-size:13px;color:var(--wait)}
.ind{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.ind div{font-size:12px;color:var(--mute);background:rgba(var(--k7-12-32),.72);border:1px solid rgba(var(--k60-90-200),.26);border-radius:12px;padding:10px}
.ind b{display:block;color:var(--text);font-size:15px;margin-top:3px;font-variant-numeric:tabular-nums}
.status{font-size:12px;color:var(--mute);display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--buy);margin-right:6px;box-shadow:0 0 8px var(--buy)}
.dot.stale{background:var(--wait);box-shadow:0 0 8px var(--wait)} .dot.err{background:var(--sell);box-shadow:0 0 8px var(--sell)}
.error{border-color:rgba(var(--k255-84-112),.55);background:linear-gradient(160deg,rgba(var(--k80-14-30),.7),rgba(var(--k40-8-18),.8));color:var(--err-text);font-size:13px;line-height:1.5}
.hist{width:100%;border-collapse:collapse;font-size:12.5px;font-variant-numeric:tabular-nums}
.hist td,.hist th{padding:7px 4px;border-bottom:1px solid rgba(var(--k60-90-200),.22);text-align:left}
.hist th{color:var(--mute);font-weight:600}
.hist td.BUY,.hist td.SELL{font-weight:700}
.note-box{margin-top:10px;font-size:12.5px;line-height:1.5;color:var(--wait);border:1px solid rgba(var(--k251-191-36),.45);
  background:linear-gradient(135deg,rgba(var(--k120-80-10),.40),rgba(var(--k60-40-8),.36));border-radius:14px;padding:10px 12px}
.brow{display:flex;gap:8px;margin:8px 0}
.brow input,.nin input,.cain{background:rgba(var(--k4-8-24),.82);color:var(--text);border:1px solid var(--line);border-radius:12px;font-family:var(--font)}
.brow input{flex:1;min-width:0;padding:12px;font-weight:600;font-size:16px}
.brow input:focus,.nin input:focus,.cain:focus{outline:none;border-color:var(--ac-b);box-shadow:0 0 0 3px rgba(var(--k91-123-255),.25)}
.brow button{background:linear-gradient(90deg,var(--ac-a),var(--ac-b));color:var(--on-acc);border:0;border-radius:12px;padding:0 16px;font:700 14px var(--font);cursor:pointer}
#bclear{background:rgba(var(--k30-45-100),.75);color:var(--mute);border:1px solid var(--line)}
.bgrid{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.bgrid div{background:rgba(var(--k7-12-32),.75);border:1px solid rgba(var(--k60-90-200),.30);border-radius:12px;padding:10px 12px}
.bgrid small{display:block;color:var(--mute);font-size:11.5px;margin-bottom:3px}
.bgrid b{font-size:16px;font-variant-numeric:tabular-nums}
.bgrid i{display:block;font-style:normal;color:var(--mute);font-size:11.5px;margin-top:2px}
.status-box{margin-top:10px;font-size:13px;line-height:1.55;border:1px solid rgba(var(--k79-140-255),.38);
  background:linear-gradient(135deg,rgba(var(--k25-45-110),.50),rgba(var(--k12-20-52),.62));border-radius:14px;padding:10px 12px}
.status-box .mute{color:var(--mute)} .status-box .warnline{color:var(--wait)}
.confirm{margin-top:8px;font-size:13px;line-height:1.5;border-radius:14px;padding:10px 12px;border:1px solid var(--line)}
.confirm.bad{border-color:rgba(var(--k255-84-112),.55);background:rgba(var(--k90-15-30),.45)}.confirm.bad>b{color:var(--sell)}.confirm.ok>b{color:var(--buy)}
.confirm.ok{border-color:rgba(var(--k34-224-138),.50);background:rgba(var(--k10-60-40),.42)}.confirm.wait{border-color:rgba(var(--k251-191-36),.45);background:rgba(var(--k80-58-8),.40)}.confirm.na{background:rgba(var(--k18-26-60),.7)}
.confirm ul{list-style:none;padding:0;margin:6px 0 0}.confirm li{display:flex;gap:6px;justify-content:space-between;font-size:12.5px;padding:2px 0}
.confirm .y{color:var(--buy)}.confirm .n{color:var(--sell)}.confirm small{color:var(--mute)}
.statline{font-size:12.5px;line-height:1.55;color:var(--mute);margin:0 0 10px}
.calbox{border:1px solid rgba(var(--k60-90-200),.30);border-radius:14px;padding:11px 13px;margin-bottom:12px;background:rgba(var(--k8-14-38),.7)}
.calbox h3{font-size:14px;margin:0 0 4px}.calbox .brow{margin:8px 0}
.offchip{font-size:12px;color:var(--wait);margin-top:4px}
body.onnews .tfs, body.onnews #main, body.onnews #sumcard, body.onnews #indcard, body.onnews #histcard, body.onnews #statcard, body.onnews #brokercard, body.onnews #riskcard{display:none !important}
#newsview{display:none} body.onnews #newsview{display:grid;gap:14px}
#momview{display:none} body.onnews #momview{display:grid;gap:14px}
.evs{display:flex;flex-wrap:wrap;gap:6px}
.ev{background:rgba(var(--k13-22-51),.85);color:var(--mute);border:1px solid var(--line);border-radius:12px;padding:8px 10px;font:700 12px var(--font);cursor:pointer;text-align:left;line-height:1.35}
.ev.sel{color:var(--on-tab);border-color:var(--ac-b);background:linear-gradient(180deg,rgba(var(--k52-88-224),.45),rgba(var(--k96-58-200),.35));box-shadow:0 0 14px rgba(var(--k88-110-255),.4)}.ev small{display:block;font-weight:500;color:var(--mute)}
.ev.PASCA,.ev.RILIS{border-color:rgba(var(--k251-191-36),.5)}.ev.SELESAI{opacity:.6}
.cd{font-size:28px;font-weight:800;font-variant-numeric:tabular-nums;margin:6px 0;letter-spacing:1px}
.guard{border:1px solid rgba(var(--k251-191-36),.5);background:linear-gradient(135deg,rgba(var(--k120-80-10),.40),rgba(var(--k60-40-8),.36));color:var(--guard-text);border-radius:14px;padding:10px 12px;font-size:13px;line-height:1.5}
.calday{margin:14px 0 4px;font-weight:700;font-size:13px;color:var(--text)}
.calslot{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:10px 0 2px;padding-top:8px;border-top:1px dashed rgba(var(--k60-90-200),.35)}
.calrow{display:flex;gap:10px;padding:6px 0}.calrow .cur{flex:0 0 38px;font-weight:700;font-size:12px;color:var(--mute);padding-top:2px}
.calrow .cb{flex:1;min-width:0}.calrow small{color:var(--mute);font-weight:500}.calrow .rd{margin-top:2px}
.cain{width:78px;padding:4px 7px;font:600 13px var(--font);border-radius:8px}
.pill{display:inline-block;font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;border:1px solid var(--line);color:var(--mute)}
.pill.PRA{color:var(--pill-pra);border-color:var(--pill-pra-b)}.pill.RILIS{color:var(--sell);border-color:rgba(var(--k255-84-112),.5)}.pill.PASCA{color:var(--wait);border-color:rgba(var(--k251-191-36),.5)}
.sigbox{border:1px solid rgba(var(--k60-90-200),.32);border-radius:14px;padding:11px 13px;margin-top:10px;background:rgba(var(--k8-14-38),.55)}
.sigbox .dir{font-size:20px;font-weight:800}.sigbox ul{margin:8px 0 0;padding-left:18px;font-size:13px;line-height:1.55;color:var(--text2)}
.mini{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}
.mini div{background:rgba(var(--k7-12-32),.75);border:1px solid rgba(var(--k60-90-200),.30);border-radius:12px;padding:9px 11px}.mini small{display:block;color:var(--mute);font-size:11.5px}.mini b{font-size:15px;font-variant-numeric:tabular-nums}
.nin{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:8px 0}
.nin label{display:block;font-size:11.5px;color:var(--mute)}
.nin input{width:100%;margin-top:4px;padding:10px 8px;font:600 16px var(--font)}
.nbtn{background:linear-gradient(90deg,var(--ac-a),var(--ac-b));color:var(--on-acc);border:0;border-radius:14px;padding:12px 14px;font:700 14px var(--font);cursor:pointer;width:100%;box-shadow:0 8px 24px rgba(var(--k60-90-255),.40)}
.sur{margin-top:10px;font-size:13px;line-height:1.55;border:1px solid rgba(var(--k79-140-255),.38);background:rgba(var(--k20-32-80),.55);border-radius:12px;padding:10px 12px}
.fac{list-style:none;padding:0;margin:8px 0 0;font-size:12.5px;line-height:1.5}
.fac li{padding:5px 0;border-top:1px solid rgba(var(--k60-90-200),.25);color:var(--text2)}.fac li:first-child{border-top:0}
.fac b{font-variant-numeric:tabular-nums}
details.fold>summary{cursor:pointer;font-weight:700;font-size:14px;list-style:none;display:flex;justify-content:flex-start;align-items:center;gap:6px;color:var(--text2)}
details.fold>summary::-webkit-details-marker{display:none}
details.fold>summary::after{content:"+";color:var(--accent);font-size:20px;line-height:1;margin-left:auto}
details.fold[open]>summary::after{content:"\2212"}
details.fold[open]>summary{margin-bottom:10px}
section.card.foldcard{padding:12px 16px}
section.card.foldcard+section.card.foldcard{margin-top:8px}
details.how summary{cursor:pointer;font-weight:700;font-size:15px}
details.how ol{margin:10px 0 0;padding-left:18px;font-size:13px;line-height:1.6;color:var(--text2)}
details.how li{margin-bottom:6px}
.empty{color:var(--mute);font-size:14px;text-align:center;padding:18px 0}
.disc{text-align:center;color:var(--mute);font-size:12px;line-height:1.5}
a{color:var(--link)}
a:focus-visible,button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}

/* ---- navigasi bawah ---- */
.bnav{position:fixed;left:0;right:0;bottom:0;z-index:55;padding:8px 12px calc(8px + env(safe-area-inset-bottom,0px));background:rgb(var(--k5-8-22))}
.bnav::before{content:"";position:absolute;left:0;right:0;bottom:100%;height:18px;pointer-events:none;background:linear-gradient(180deg,rgba(var(--k5-8-22),0),rgb(var(--k5-8-22)))}
.bnav>div{max-width:460px;margin:0 auto;display:grid;grid-template-columns:repeat(4,1fr);gap:4px;padding:4px;border:1px solid var(--line);border-radius:20px;background:var(--panel)}
.bnav button{background:none;border:0;color:var(--mute);display:flex;flex-direction:column;align-items:center;gap:2px;
  font:600 11.5px var(--font);padding:7px 0;border-radius:16px;cursor:pointer;transition:.18s}
.bnav .bi{width:auto;height:auto;display:grid;place-items:center}
.bnav .bi svg{width:23px;height:23px;display:block}
.bnav button.on{color:var(--on-acc);background:linear-gradient(135deg,var(--ac-a),var(--ac-b));box-shadow:0 0 14px rgba(var(--k80-110-255),.55)}

.stg{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin:8px 0}
.stg div{border:1px solid var(--line);border-radius:12px;padding:10px;background:rgba(var(--k13-22-51),.6)}
.stg small{display:block;color:var(--mute);font-size:12px}.stg b{font-size:22px;color:var(--text)}
.imp{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px;vertical-align:middle;background:var(--sell)}.imp.medium{background:var(--wait)}
.calf{display:flex;gap:8px;margin:8px 0;flex-wrap:wrap}
.calf button{background:rgba(var(--k13-22-51),.85);color:var(--mute);border:1px solid var(--line);border-radius:999px;padding:6px 14px;font:700 12.5px var(--font);cursor:pointer}
.calf button.on{color:var(--on-acc);border-color:transparent;background:linear-gradient(90deg,var(--ac-a),var(--ac-b))}
/* ---- layar per menu bawah (v19.53): memilih menu MENGGANTI isi layar seperti aplikasi CRT; NEWS punya empat layar sendiri ---- */
body:not(.onnews)[data-view="home"] :is(#sumcard,#indcard,#histcard,#statcard,#riskcard,#brokercard){display:none!important}
body:not(.onnews)[data-view="ana"] :is(#main,#histcard,#statcard,#riskcard,#brokercard){display:none!important}
body:not(.onnews)[data-view="his"] :is(#main,#sumcard,#indcard,#riskcard,#brokercard){display:none!important}
body:not(.onnews)[data-view="set"] :is(#main,#sumcard,#indcard,#histcard,#statcard){display:none!important}
/* NEWS: Radar (acara + hitung mundur + arah + angka), Kalender, Analisis, Log */
body.onnews[data-view="home"] #newsview>:not(#nv-evs):not(#nv-main):not(#numcard){display:none!important}
body.onnews[data-view="his"] #momview, body.onnews[data-view="ana"] #momview, body.onnews[data-view="set"] #momview{display:none!important}
body.onnews[data-view="his"] #newsview>:not(#calcard):not(#nv-foot){display:none!important}
body.onnews[data-view="ana"] #newsview>:not(#newsan):not(#nv-react):not(#nv-how){display:none!important}
body.onnews[data-view="set"] #newsview>:not(#newslog){display:none!important}
body:not([data-view="home"]) .disc{display:none}
@media (prefers-reduced-motion:reduce){.bar>div,.tab,.tf,.bnav .bi{transition:none}}
</style>
</head>
<body data-view="home">
<main>
  <header class="brand"><img src="icon-192.png?v=19.62" alt="" width="48" height="48"><div class="bt"><b>GEGER</b><span>TRADING SIGNAL</span></div></header>
  <div class="stick">
  <div class="tabs" role="tablist" aria-label="Pilih instrumen">
    <button class="tab" role="tab" id="tab-XAUUSD" data-sym="XAUUSD"><span class="ti" aria-hidden="true"></span><span>XAUUSD</span></button>
    <button class="tab" role="tab" id="tab-NASDAQ" data-sym="NASDAQ"><span class="ti" aria-hidden="true"></span><span>NASDAQ</span></button>
    <button class="tab" role="tab" id="tab-BTCUSD" data-sym="BTCUSD"><span class="ti" aria-hidden="true"></span><span>BTCUSD</span></button>
    <button class="tab" role="tab" id="tab-NEWS" data-sym="NEWS"><span class="ti" aria-hidden="true"></span><span>NEWS</span></button>
  </div>
  <div class="gayas" aria-label="Gaya trading">
    <button type="button" class="gy" data-g="M5"><b>Scalping</b><small>M5</small></button>
    <button type="button" class="gy" data-g="M15 M30"><b>Day Trade</b><small>M15 · M30</small></button>
    <button type="button" class="gy" data-g="H1"><b>Swing</b><small>H1</small></button>
  </div>
  <div class="tfs" role="tablist" aria-label="Pilih timeframe">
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
  <section class="card" id="statcard" hidden>
    <h2>Statistik pada data yang dimuat</h2>
    <div class="stg" id="stg"></div>
    <p class="note" id="statn"></p>
  </section>
  <section class="card" id="histcard" hidden>
    <h2>Riwayat sinyal (dihitung ulang dari data candle)</h2>
    <p class="statline" id="stats"></p>
    <table class="hist"><thead><tr><th>Terbit (UTC)</th><th>Arah</th><th>Entry</th><th>Hasil</th></tr></thead>
    <tbody id="hist"></tbody></table>
  </section>
  <p class="note card" id="vempty" hidden style="text-align:center">Belum ada isi untuk bagian ini pada instrumen yang dipilih.</p>
  <div class="status"><span><i class="dot" id="dot"></i><span id="stat">menghubungkan…</span></span><span id="src"></span></div>
  <p class="disc">Bukan saran investasi. Trading berisiko. Level dihitung dari ATR dan indikator, bukan prediksi harga.<br>Versi <span id="appver">19.47</span> NEWS · dual-instrument: 7 setup / 3 keluarga strategi + filter VWAP/ADX/ATR + konfirmasi M1 wajib + proteksi entry terlambat + risiko terpisah + sinyal news BUY/SELL · data langsung dari MT5 (EA) + notifikasi</p>
</main>

<nav class="bnav" aria-label="Navigasi"><div>
  <button type="button" data-nav="home" class="on"><span class="bi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 11 12 3.8 20.5 11"/><path d="M5.8 9.6V20h12.4V9.6"/><path d="M10 20v-5.5h4V20"/></svg></span><span class="bl">Beranda</span></button>
  <button type="button" data-nav="his"><span class="bi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.6"/><path d="M12 7.2V12l3.2 2"/></svg></span><span class="bl">Riwayat</span></button>
  <button type="button" data-nav="ana"><span class="bi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 20v-7M10.3 20V5M15.6 20v-9.5M20.5 20v-5"/></svg></span><span class="bl">Analitik</span></button>
  <button type="button" data-nav="set"><span class="bi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2.2"/><circle cx="9" cy="17" r="2.2"/></svg></span><span class="bl">Pengaturan</span></button>
</div></nav>

<script>
/* v19.66: di GitHub Pages tidak ada server; jawaban /api dibaca dari cabang `data` repo (ditulis worker) */
(function(){
  if(!location.hostname.endsWith("github.io")) return;
  const real = window.fetch.bind(window), repo = location.hostname.split(".")[0] + "/" + location.pathname.split("/")[1];
  let doc = null, at = 0, job = null;
  async function pull(){
    try{ const r = await real(`https://api.github.com/repos/${repo}/contents/data.json?ref=data`,{headers:{Accept:"application/vnd.github.raw+json"},cache:"no-cache"}); if(r.ok) return await r.json(); }catch(e){}
    const r = await real(`https://raw.githubusercontent.com/${repo}/data/data.json`,{cache:"no-store"});   // cadangan bila kuota API habis (bisa telat 5 menit)
    if(!r.ok) throw new Error("data belum ada");
    return await r.json();
  }
  function load(){
    if(doc && Date.now()-at < 75000) return Promise.resolve(doc);
    if(!job) job = pull().then(j=>{ if(!doc || j.at >= doc.at) doc = j; at = Date.now(); return doc; }).finally(()=>{ job = null; });
    return job;
  }
  const reply = j => new Response(JSON.stringify(j),{headers:{"Content-Type":"application/json"}});
  window.fetch = async function(u, o){
    if(typeof u !== "string" || !/^\/(api\/|healthz)/.test(u)) return real(u, o);
    if(u.startsWith("/api/offset")) return reply({saved:false, shared:false});
    const d = await load(), q = new URL(u, location.origin);
    let key = u;
    if(q.pathname === "/api/news") key = d.api["/api/news?id="+q.searchParams.get("id")] ? "/api/news?id="+q.searchParams.get("id") : "/api/news";
    if(q.pathname === "/api/quote") return reply({price:null, message:"Penyesuaian harga tidak tersedia di dasbor ini (harga sudah dari MT5)."});
    if(!d.api[key]) throw new Error("data belum ada");
    const j = JSON.parse(JSON.stringify(d.api[key]));
    if(j.now) j.now = new Date().toISOString();     // supaya "diperbarui ... menit lalu" jujur
    return reply(j);
  };
})();
</script>
<script>
const $ = id => document.getElementById(id);
const ICONS = {
  XAUUSD:{c:"var(--ic-gold)", s:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7.4 6.5h9.2l2.3 5.2H5.1z"/><path d="M2.6 12.9h8.4l1 3.9H1.5zM13 12.9h8.4l1.1 3.9H14z" opacity=".82"/><path d="M1.5 18h21v1.6h-21z" opacity=".5"/></svg>'},
  NASDAQ:{c:"var(--ic-nas)", s:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l5-5.2 4 3L20.5 6"/><path d="M15 6h5.5v5.5"/></svg>'},
  BTCUSD:{c:"var(--ic-btc)", s:'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="currentColor"/><text x="12" y="16.8" text-anchor="middle" font-size="13.5" font-weight="900" fill="#050816" font-family="Arial,Helvetica,sans-serif">B</text></svg>'},
  NEWS:{c:"var(--ic-news)", s:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3.5" width="16" height="17" rx="2.6"/><path d="M8 8.2h8M8 12h8M8 15.8h5"/></svg>'}
};
document.querySelectorAll(".tab").forEach(b=>{ const i = ICONS[b.dataset.sym], t = b.querySelector(".ti"); if(i && t) t.innerHTML = i.s; });
const fmt = (n, d=2) => n == null ? "–" : Number(n).toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d});
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let last = null;
const SYMS = ["XAUUSD","NASDAQ","BTCUSD","NEWS"];
const TFS = ["M5","M15","M30","H1"];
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
  const area = path + "L" + x(pts.length-1).toFixed(1) + " " + (H-pb) + "L" + x(0).toFixed(1) + " " + (H-pb) + "Z";
  let g = `<defs><linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--ch-area)" stop-opacity=".38"/><stop offset="1" style="stop-color:var(--ch-area)" stop-opacity="0"/></linearGradient></defs><path d="${area}" fill="url(#cg)"/><path d="${path}" fill="none" style="stroke:var(--ch-line)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>`;
  const line=(v,c,l,dash)=>`<line x1="${pl}" x2="${W-pr}" y1="${y(v)}" y2="${y(v)}" style="stroke:${c}" stroke-width="1" ${dash?'stroke-dasharray="4 3"':''}/>
    <text x="${W-pr+4}" y="${y(v)+3.5}" style="fill:${c}" font-size="10">${l}</text>`;
  if(L){
    g += line(L.entry,"var(--ch-entry)","Entry",true) + line(L.stop_loss,"var(--sell)","SL",true);
    L.tp.forEach((v,i)=>{ g += line(v,"var(--buy)","TP"+(i+1),true); });
  }
  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Grafik harga penutupan H1, 48 candle terakhir">${g}</svg>`;
}

function showGuard(list){
  const g = $("newsguard"); if(!g) return;
  const t = (list||[]).map(x=>x.text);
  g.hidden = !t.length || cur==="NEWS"; g.textContent = "⚠ " + t.join(" ⚠ ");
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
    <div class="top"><div class="ttl"><span class="sico" style="color:${(ICONS[sig.symbol]||{}).c||"var(--link)"}">${(ICONS[sig.symbol]||{}).s||""}</span><div><h1>${esc(sig.label || sig.symbol)}</h1><div class="sub">${esc(sig.timeframe)} · candle tertutup ${esc(sig.candle_time.slice(0,16).replace("T"," "))} UTC</div></div></div>
    <span class="badge ${badgeCls}">${badgeTxt}</span></div>
    <div class="price">${fp(live)}</div>
    ${sig.broker_native?`<div class="offchip" style="color:var(--buy)">Harga langsung dari MT5 kamu (${esc(sig.broker_symbol||"")}) · tidak perlu disamakan</div>`
      :(OFF?`<div class="offchip">Harga disesuaikan ke broker/TradingView (${OFF.v>0?"+":""}${fmt(OFF.v)} dari data aplikasi)</div>`:"")}
    ${status}
    ${sig.note?`<div class="note-box">${esc(sig.note)}</div>`:""}
    <div class="chart">${chartSVG(sig)}</div>
    ${L?`<div class="legend"><span><i style="background:var(--ch-entry)"></i>Entry</span><span><i style="background:var(--sell)"></i>Stop loss</span><span><i style="background:var(--buy)"></i>Take profit</span></div>`:""}
    ${L?`<div class="grid" style="margin-top:12px">${cells}</div>`:`<p class="empty">${closed?"Pasar tampaknya tutup.":"Belum ada setup yang cukup selaras."} Tidak ada level entry saat ini.<br><small>Kotak konfirmasi M1 akan muncul di sini begitu ada sinyal BUY atau SELL aktif.</small></p>`}
    <div style="margin-top:14px"><div class="row"><span>Tingkat keyakinan${A?" (saat terbit)":""}</span><b>${conf}%</b></div>
    <div class="bar" role="progressbar" aria-valuenow="${conf}" aria-valuemin="0" aria-valuemax="100"><div style="width:${conf}%"></div></div>
    <p class="note">Keselarasan strategi${A?" (saat terbit)":""}, bukan peluang profit.</p></div>
    ${engineBox(sig.strategy_engine)}
    `;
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
const CALF = () => { const v = ls("calf"); return v==="high"||v==="medium" ? v : "all"; };
function calCardHtml(c){
  if(!c) return "";
  const act = CALACT(), flt = CALF(), days = c.days || 8;
  // berita kalender + jadwal resmi radar (FOMC, NFP, CPI, PPI, PCE, ...) digabung jadi satu daftar 1 bulan
  const rad = (c.radar||[]).map(r=>({id:r.id, currency:"USD", title:r.label, t0:r.t0, slot:r.t0, status:r.status, minutes:r.minutes,
    impact:"high", category:"Radar", source:"radar", relevance:"langsung", forecast:null, previous:null, actual:null, reading:{}, radar:true, confirmed:r.confirmed}));
  const all = (c.events||[]).concat(rad).sort((x,y)=> x.t0<y.t0?-1:x.t0>y.t0?1:0);
  const nH = all.filter(e=>e.impact==="high").length, nM = all.filter(e=>e.impact==="medium").length;
  const evs = all.filter(e=> flt==="all" || e.impact===flt);
  const gd = (c.guard||[]).map(g=>`<div class="guard" style="margin-bottom:8px">⚠ ${esc(g.text)}</div>`).join("");
  const feedWarn = c.feed && !c.feed.ok ? `<p class="note">Kalender Forex Factory belum terbaca (${esc(c.feed.error||"tidak ada respons")}). Yang tampil: jadwal resmi radar dan catatan manual.</p>` : "";
  const dk = iso => new Date(iso).toLocaleDateString("id-ID",{...WIB,weekday:"long",day:"numeric",month:"short"});
  const fu = c.feed_until ? new Date(c.feed_until).toLocaleDateString("id-ID",{...WIB,day:"numeric",month:"short"}) : "";
  const title = `Kalender news · ${c.currencies==="ALL"?"semua mata uang":esc((c.currencies||["USD"]).join("/"))} · ${days} hari`;
  const chips = `<div class="calf" role="group" aria-label="Filter dampak">${[["all","Semua ("+(nH+nM)+")"],["high","High ("+nH+")"],["medium","Medium ("+nM+")"]].map(([k,l])=>`<button type="button" data-calf="${k}" class="${flt===k?"on":""}">${l}</button>`).join("")}</div>`;
  if(!evs.length) return `<section class="card" id="calcard"><h2>${title}</h2>${gd}${feedWarn}${chips}<p class="note">Tidak ada berita ${flt==="all"?"high atau medium":flt} dalam ${days} hari ke depan.</p></section>`;
  const today = dk(new Date().toISOString()), tom = dk(new Date(Date.now()+864e5).toISOString());
  let html = "", lastDay = "", lastSlot = "";
  evs.forEach(e=>{
    const d = dk(e.t0);
    if(d !== lastDay){ html += `<div class="calday">${d===today?"Hari ini · ":d===tom?"Besok · ":""}${esc(d)}</div>`; lastDay = d; lastSlot = ""; }
    if(e.slot !== lastSlot){ html += `<div class="calslot"><b>${esc(wibShort(e.slot).split(" ").pop())} WIB</b><span class="pill ${e.status}">${STATUS[e.status]}</span><small data-cd="${esc(e.slot)}">${esc(countdownText(e.slot))}</small></div>`; lastSlot = e.slot; }
    const imp = `<span class="imp ${e.impact}" title="${e.impact==="high"?"High impact":"Medium impact"}"></span>`;
    if(e.radar){
      html += `<div class="calrow"><span class="cur">${esc(e.currency)}</span><div class="cb">${imp}<b>${esc(e.title)}</b>${e.confirmed?"":" ≈"} <small>Radar · jadwal resmi</small>
      <div><small>Angka, arah, dan sinyal berita ini ada di menu Radar.${e.confirmed?"":" Tanggal masih perkiraan."}</small></div></div></div>`;
      return;
    }
    const r = e.reading || {}, typed = act[e.id] || "";
    const canType = e.sign != null && e.forecast && !e.actual;
    const inp = canType ? `<input class="cain" data-id="${esc(e.id)}" value="${esc(typed)}" inputmode="decimal" autocomplete="off" placeholder="Actual" aria-label="Actual ${esc(e.title)}">` : "";
    const lean = r.gold ? `<b class="${r.gold}">Emas: ${r.gold}</b> · ` : "";
    html += `<div class="calrow"><span class="cur">${esc(e.currency)}</span><div class="cb">${imp}<b>${esc(e.title)}</b> <small>${esc(e.category)}${e.impact!=="high"?" · medium":""}${e.source==="feed"?"":" · "+esc(e.source)}${e.relevance==="langsung"?"":" · dampak tidak langsung"}</small>
      <div><small>Perkiraan ${esc(e.forecast||"–")} · Sebelumnya ${esc(e.previous||"–")} · Actual ${e.actual?`<b style="color:var(--text)">${esc(e.actual)}</b>`:(inp||"–")}</small></div>
      ${r.text?`<div class="rd"><small>${lean}${esc(r.text)}</small></div>`:""}</div></div>`;
  });
  const cover = fu ? `Data Forex Factory baru tersedia sampai ${esc(fu)} WIB (feed gratis hanya memuat pekan ini dan pekan depan). Setelah tanggal itu hanya jadwal resmi radar (high-impact) yang tampil; berita medium dan high lainnya akan muncul sendiri saat feed memuatnya.` : `Berita dari kalender Forex Factory memuat pekan ini dan pekan depan; setelahnya hanya jadwal resmi radar (high-impact) yang tampil.`;
  return `<section class="card" id="calcard"><h2>${title}</h2>${gd}${feedWarn}${chips}
    <p class="note">Titik <span class="imp high"></span> = high, <span class="imp medium"></span> = medium. Jam WIB. ${cover} Bila Actual belum terbaca otomatis, ketik di kolom Actual (tekan Enter) untuk melihat pembacaan kejutan.</p>${html}
    <p class="note" style="margin-top:10px">Lapisan ini <b>tidak memberi sinyal Entry/SL/TP</b>: untuk berita-berita ini belum ada riwayat reaksi harga di aplikasi. Isinya: hitung mundur, angka, pembacaan kejutan, dan peringatan "hindari entry baru" di sekitar jam rilis. Notifikasi dan peringatan hanya untuk berita high; medium hanya ditampilkan. Arah untuk emas hanya untuk berita USD (tambahkan mata uang lain lewat NEWS_CAL_CURRENCIES).</p></section>`;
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
  const impactCard = mi.nasdaq && mi.xauusd ? `<section class="card" id="nv-impact"><h2>Dampak NEWS lintas instrumen</h2><p class="note">Mesin aturan transparan · bukan prediksi AI</p><h3 style="margin-top:12px">NASDAQ</h3>${miItem(mi.nasdaq)}<h3 style="margin-top:14px">XAUUSD</h3>${miItem(mi.xauusd)}<p class="note" style="margin-top:8px">${esc(mi.disclaimer||"")}</p></section>` : "";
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
  const RES = {BENAR:["BENAR ✓","tp"], SALAH:["SALAH ✗","sl"], NETRAL:["NETRAL","WAIT"], BERBALIK:["SEMPAT BENAR, LALU BERBALIK ↩","rev"], "TIDAK TERUKUR":["tidak terukur","WAIT"]};
  const logRows = ((L && L.entries) || []).map(x=>{ const r = x.result ? RES[x.result]||[x.result,"WAIT"] : ["BERJALAN","WAIT"];
    return `<tr><td>${esc(wibShort(x.issued))}</td><td>${esc(x.short)}<br><small>${x.kind==="BIAS"?"arah news (terkunci)":x.kind==="PRA"?"sinyal pra-news":"sinyal entry"}</small></td><td class="${esc(x.direction)}">${esc(x.direction)}</td><td>${px(x.entry)}</td>
      <td class="${r[1]}"><b>${esc(r[0])}</b>${x.why?`<br><small>${esc(x.why)}${x.move!=null?` · ${x.move>0?"+":""}${fmt(x.move)} poin`:""}</small>`:""}</td></tr>`; }).join("");
  const sline = (name, t) => t && t.total ? `<b>${name}:</b> ${t.resolved ? `<b class="tp">${t.benar} benar</b>, <b class="sl">${t.salah} salah</b>${t.berbalik?`, <b class="rev">${t.berbalik} sempat benar lalu berbalik</b>`:""} (akurasi ${t.acc}%)` : "belum ada yang selesai dinilai"}${t.netral?`, ${t.netral} netral`:""}${t.berjalan?`, ${t.berjalan} berjalan`:""}. ` : "";
  const logSummary = sline("Sinyal pra-news", BK.PRA) + sline("Sinyal entry (setelah rilis)", BK.ENTRY) + sline("Arah news (terkunci)", BK.BIAS);
  const logCard = `<section class="card" id="newslog"><h2>Riwayat sinyal news</h2>
    <p class="note">${logSummary || "Belum ada sinyal news yang diterbitkan sejak pencatatan ini aktif."}
      Sinyal berlevel: benar = TP1 tersentuh lebih dulu, salah = SL lebih dulu (sinyal pra-news dinilai sampai 60 menit setelah rilis, sinyal setelah rilis 60 menit sejak terbit). Arah news terkunci: benar bila 30 menit sejak rilis harga searah arah itu (tanpa level). "Sempat benar, lalu berbalik" = harga sempat bergerak jauh searah sinyal tetapi akhirnya SL kena atau berbalik di menit ke-30; tidak dihitung benar, dan tetap masuk penyebut akurasi.</p>
    ${logRows ? `<table class="hist"><thead><tr><th>Terbit (WIB)</th><th>Berita</th><th>Arah</th><th>Entry</th><th>Hasil</th></tr></thead><tbody>${logRows}</tbody></table>` : ""}</section>`;
  const AN = f.analysis;
  const anList = AN ? AN.checklist.map(c=>`<li>${c.ok?"✅":"▫️"} <b>${esc(c.label)}</b>: ${esc(c.detail)}</li>`).join("") : "";
  const anAsp = AN ? AN.aspects.map(a=>`<tr><td>${esc(a.label)}</td><td class="${a.vote==null||a.vote_name==="netral"?"WAIT":esc(a.vote_name)}">${a.vote==null?"–":`${esc(a.vote_name)} (${a.vote>0?"+":""}${fmt(a.vote)})`}</td><td><small>${esc(a.note||"")}</small></td></tr>`).join("") : "";
  const anHl = AN ? AN.headlines.map(h=>`<li>${h.link?`<a href="${esc(h.link)}" target="_blank" rel="noopener noreferrer">${esc(h.title)}</a>`:esc(h.title)} <small>${esc(h.source||"")}${h.ts?` · ${esc(wibShort(new Date(h.ts*1000).toISOString()))}`:""}</small></li>`).join("") : "";
  const FU = AN && AN.fusion;
  const anCard = AN ? `<section class="card" id="newsan"><h2>Analisis lengkap sebelum sinyal</h2>
    <ul style="list-style:none;padding:0;margin:6px 0;font-size:14px;line-height:1.7">${anList}</ul>
    <p class="note">Bias gabungan: <b class="${FU.bias}">${FU.bias==="WAIT"?"BELUM ADA":esc(FU.bias)+" "+FU.confidence+"%"}</b> · ${FU.available} aspek terkumpul${FU.score!=null?` · skor ${FU.score>0?"+":""}${fmt(FU.score)}`:""}. ${FU.reasons.map(esc).join(" ")}</p>
    <table class="hist"><thead><tr><th>Aspek</th><th>Suara</th><th>Dasar</th></tr></thead><tbody>${anAsp}</tbody></table>
    ${AN.ai && AN.ai.ok ? `<p class="note"><b>Analisis AI (${esc(AN.ai.model||"")}):</b> ${esc(AN.ai.summary)}${AN.ai.risks&&AN.ai.risks.length?` Risiko: ${AN.ai.risks.map(esc).join("; ")}.`:""}</p>` : ""}
    ${anHl ? `<p class="note" style="margin-bottom:2px"><b>Berita terkini</b> (judul dari RSS, bukan ringkasan isi):</p><ul class="note" style="margin-top:2px;padding-left:18px">${anHl}</ul>` : ""}
    ${AN.notes && AN.notes.length ? `<p class="note">${AN.notes.map(esc).join(" ")}</p>` : ""}
    <p class="note">Bias ini informatif dan dicatat di riwayat untuk diukur akurasinya. Sinyal entry hanya keluar bila minimal 3 aspek terkumpul dan analisis lengkap tidak berlawanan kuat. Bukan saran investasi.</p></section>` : "";
  v.innerHTML = `
    <div class="evs" id="nv-evs">${evs}</div>
    ${calCardHtml(j.calendar)}
    <section class="card" id="nv-main">
      <div class="top"><div><h1 style="font-size:19px">${esc(f.label)}</h1><div class="sub">${esc(wibFull(f.t0))}<br>${esc(utcTxt(f.t0))}${f.confirmed?"":" · tanggal perkiraan"}</div></div><span class="pill ${f.status}">${STATUS[f.status]}</span></div>
      <div class="cd" id="cd" data-t0="${esc(f.t0)}">${esc(countdownText(f.t0))}</div>
      <div class="sub">XAUUSD ${f.live_price!=null?`<b style="color:var(--text)">${px(f.live_price)}</b>`:"(harga belum tersedia)"}${f.h1_label?` · tren H1: ${esc(f.h1_label)}`:""}${offX?` · disesuaikan ke broker (${sgn(offX.v)})`:""}</div>
      <div class="sigbox"><div class="dir ${dirCls}">${esc(title)}: ${esc(dirTxt)}${s.strength?` (${esc(s.strength)})`:""}${s.confidence?` · kekuatan bukti ${s.confidence}%`:""}</div><ul>${reasons}</ul>${lockedAfter}${factorsHtml(s.factors)}${lv}${sd}
        <p class="note" style="margin-top:8px">Kekuatan bukti = seberapa selaras faktor-faktor di atas, <b>bukan peluang menang</b>.</p></div>
      ${fomc}
    </section>
    ${numcard}
    ${anCard}
    ${logCard}
    <section class="card" id="nv-react"><h2>Riwayat reaksi XAUUSD pada berita ini</h2>${prog}${stats || (prog?"":'<p class="note">Belum ada data riwayat.</p>')}</section>
    <section class="card" id="nv-how">${HOW}</section>
    <p class="note" id="nv-foot">Jadwal radar: Federal Reserve (FOMC), BLS (NFP, CPI, PPI), BEA (PCE), Census (Retail Sales). Kalender high-impact: Forex Factory. Tanda ≈ = tanggal perkiraan. Harga: ${esc(j.source||"–")}.
      Sinyal XAUUSD lama tetap dihitung dari tren H1, riwayat reaksi, angka berita, dan reaksi harga. Itu kecenderungan, bukan prediksi. Rilis berita adalah momen paling berisiko: spread melebar, slippage besar. Uji di akun demo dulu.</p>`;
  v.querySelectorAll(".ev").forEach(b=>b.addEventListener("click",()=>{ newsId = b.dataset.id; loadNews(); }));
  v.querySelectorAll(".cain").forEach(i=>i.addEventListener("keydown",ev=>{
    if(ev.key!=="Enter") return;
    const m = CALACT(), val = i.value.trim();
    if(val) m[i.dataset.id] = val; else delete m[i.dataset.id];
    ls("calact", Object.keys(m).length ? JSON.stringify(m) : "");
    i.blur(); loadNews(true);
  }));
  v.querySelectorAll(".calf button").forEach(b=>b.addEventListener("click",()=>{ ls("calf", b.dataset.calf); renderNews(newsData); }));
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
  const wasNews = document.body.classList.contains("onnews");
  document.body.classList.toggle("onnews", sym==="NEWS");
  if(wasNews !== (sym==="NEWS")) newsNav(true);
  cur = sym; curTF = tf; seq++; last = null; lastConfirm = null; OFF = loadOff(sym); calMsg = ""; renderCal();
  $("bp").value = ls("bp_"+sym); $("sp").value = ls("sp_"+sym); $("brokercard").hidden = true;
  history.replaceState(null,"","#"+sym.toLowerCase()+"-"+tf.toLowerCase());
  document.querySelectorAll(".tab").forEach(b=>b.setAttribute("aria-selected", b.dataset.sym===sym));
  document.querySelectorAll(".tf").forEach(b=>b.setAttribute("aria-selected", b.dataset.tf===tf));
  syncGaya(tf);
  $("main").innerHTML = '<div class="empty" id="loading">Mengambil data pasar…</div>';
  ["sumcard","indcard","histcard","statcard"].forEach(i=>$(i).hidden=true);
  $("err").hidden = true; $("src").textContent = ""; $("stat").textContent = "menghubungkan…";
  if(sym==="NEWS"){ history.replaceState(null,"","#news"); seq++; $("newsview").innerHTML = '<div class="card empty">Mengambil jadwal dan riwayat berita…</div>'; loadNews(); return; }
  load();
}
document.querySelectorAll(".tab").forEach(b=>b.addEventListener("click",()=>switchView(b.dataset.sym, curTF)));
document.querySelectorAll(".tf").forEach(b=>b.addEventListener("click",()=>switchView(cur, b.dataset.tf)));
/* v19.67: gaya trading = pilihan cepat timeframe; mesin sinyal tidak berubah */
function syncGaya(tf){ document.querySelectorAll(".gy").forEach(b=>b.setAttribute("aria-pressed", b.dataset.g.split(" ").includes(tf))); }
document.querySelectorAll(".gy").forEach(b=>b.addEventListener("click",()=>{ const t=b.dataset.g.split(" "); if(!t.includes(curTF)) switchView(cur, t[0]); }));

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
  const cs = st && st.calc;
  $("statcard").hidden = !cs;
  if(cs){
    const c1 = (a,v)=>`<div><small>${a}</small><b>${v}</b></div>`, f1 = v=>Number(v).toFixed(1);
    $("stg").innerHTML = c1("Trade selesai", cs.n) + c1("Win rate (TP3)", cs.win_rate==null?"-":f1(cs.win_rate)+"%") + c1("Profit factor", cs.pf==null?"-":Number(cs.pf).toFixed(2)) + c1("Max drawdown", cs.n?f1(cs.max_dd)+"R":"-");
    $("statn").textContent = `Dihitung dari ${cs.n} sinyal yang sudah selesai di data yang dimuat (${cs.open?"1 masih jalan, ":""}${cs.other?cs.other+" kedaluwarsa atau berbalik, ":""}tidak dihitung; tahan sampai SL atau TP3, tanpa spread; TP1 tercapai ${cs.tp1_rate==null?"-":f1(cs.tp1_rate)+"%"}). Sampel kecil: bukan bukti untung, hanya gambaran pada data ini.`;
  }
  $("hist").innerHTML = rows.slice(0,10).map(x=>`<tr><td>${esc(x.time.slice(5,16).replace("T"," "))}</td><td class="${x.direction}">${x.direction}</td><td>${fp(x.entry)}</td><td>${esc(outText(x.outcome,x.tp_hit))}</td></tr>`).join("");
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
async function cycle(){ await load(); setTimeout(cycle, cur==="NEWS" ? newsDelay : ((last && last.signal) ? 30000 : 5000)); }
document.body.classList.toggle("onnews", cur==="NEWS");
document.querySelectorAll(".tab").forEach(b=>b.setAttribute("aria-selected", b.dataset.sym===cur));
document.querySelectorAll(".tf").forEach(b=>b.setAttribute("aria-selected", b.dataset.tf===curTF));
syncGaya(curTF);
$("bp").value = ls("bp_"+cur); $("sp").value = ls("sp_"+cur);
OFF = loadOff(cur); renderCal();
cycle(); setInterval(tick, 15000);

// ---- navigasi bawah (v19.53): memilih menu MENGGANTI layar, tidak menggulir; data tidak diubah ----
// Tab NEWS punya empat layar sendiri: Radar, Kalender, Analisis, Log.
const NAVN = {
  normal:{home:["Beranda",null], his:["Riwayat",null], ana:["Analitik",null], set:["Pengaturan",null]},
  news:{home:["Radar",'<path d="M3 12h4l3-8 4 16 3-8h4"/>'], his:["Kalender",'<rect x="4" y="5.5" width="16" height="14" rx="2.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>'],
        ana:["Analisis",null], set:["Log",'<path d="M9 6.5h11M9 12h11M9 17.5h11"/><circle cx="4.6" cy="6.5" r="1"/><circle cx="4.6" cy="12" r="1"/><circle cx="4.6" cy="17.5" r="1"/>']}
};
function newsNav(reset){
  const m = document.body.classList.contains("onnews") ? NAVN.news : NAVN.normal;
  document.querySelectorAll(".bnav button").forEach(b=>{
    const k = b.dataset.nav, svg = b.querySelector("svg");
    if(svg.dataset.orig==null) svg.dataset.orig = svg.innerHTML;
    b.querySelector(".bl").textContent = m[k][0];
    svg.innerHTML = m[k][1] || svg.dataset.orig;
  });
  if(reset) showView("home");
}
function showView(k){
  document.body.dataset.view = k;
  document.querySelectorAll(".bnav button").forEach(b=>b.classList.toggle("on", b.dataset.nav===k));
  if(k==="set" && !document.body.classList.contains("onnews")) document.querySelectorAll("#riskcard details,#brokercard details").forEach(d=>{ d.open = true; });
  window.scrollTo(0,0); updEmpty();
}
function updEmpty(){
  const vis = [...document.querySelectorAll("main > .card, main > section > .card")].some(e=>e.id!=="vempty" && e.id!=="err" && !e.hidden && e.offsetParent!==null);
  $("vempty").hidden = document.body.dataset.view==="home" || vis;
}
document.querySelectorAll(".bnav button").forEach(b=>b.addEventListener("click",()=>showView(b.dataset.nav)));
setInterval(updEmpty, 800);
newsNav(false);
</script>
</body>
</html>
'''
