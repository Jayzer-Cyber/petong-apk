HTML_APP = r"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>Petong DC</title>
<style>
:root{--bg:#0d1321;--card:#162032;--bdr:rgba(255,255,255,.08);--blue:#1d4ed8;--acc:#10b981;--txt:#f8fafc;--mut:#94a3b8}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{margin:0;padding:0 0 28px;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:var(--bg);color:var(--txt);line-height:1.45}
.hdr{position:sticky;top:0;z-index:50;display:flex;justify-content:space-between;align-items:center;padding:14px 16px;background:var(--blue);box-shadow:0 4px 16px rgba(0,0,0,.35)}
.hdr b{font-size:16px;font-weight:800;color:#ffffff;letter-spacing:.3px}
#sewaBadge{background:rgba(15,23,42,.35);color:#ffffff;border:1px solid rgba(255,255,255,.25);padding:5px 11px;border-radius:10px;font-size:11px;font-weight:700}
#layarLisensi,#layarUtama{max-width:540px;margin:0 auto;padding:14px}
.card{background:var(--card);border:1px solid var(--bdr);border-radius:16px;padding:15px;margin-bottom:14px;box-shadow:0 8px 24px rgba(0,0,0,.28)}
#m0 > .card{background:transparent;border:none;box-shadow:none;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.banner-top{grid-column:1 / -1;background:var(--card);border:1px solid var(--bdr);border-radius:16px;padding:15px 16px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 6px 20px rgba(0,0,0,.25)}
.bt-title{font-size:15px;font-weight:800;color:#ffffff;margin-bottom:3px}
.bt-sub{font-size:12px;color:var(--mut)}
.bt-ico{font-size:26px;background:rgba(59,130,246,.15);padding:10px;border-radius:14px}
button.m-item{width:100%;background:var(--card);border:1px solid var(--bdr);border-radius:16px;padding:16px 12px;margin:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:8px;cursor:pointer;color:var(--txt);box-shadow:0 6px 18px rgba(0,0,0,.22);transition:transform .15s,border-color .15s}
button.m-item:active{transform:scale(.97);border-color:#3b82f6}
button.m-item > span:first-child{font-size:13px;font-weight:700;color:#f1f5f9;line-height:1.35}
.m-no{display:inline-block;background:rgba(59,130,246,.18);color:#60a5fa;font-size:10.5px;font-weight:800;padding:2px 7px;border-radius:6px;margin-bottom:4px}
.m-st{padding:3px 10px;border-radius:999px;font-size:10.5px;font-weight:800;background:rgba(148,163,184,.15);color:#cbd5e1}
.st-on{background:rgba(16,185,129,.22);color:#34d399;border:1px solid rgba(16,185,129,.4)}
.st-off{background:rgba(239,68,68,.2);color:#f87171;border:1px solid rgba(239,68,68,.35)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:8px}
.lbl{display:block;font-size:11.5px;color:var(--mut);margin-bottom:4px;font-weight:600}
input,select,textarea{width:100%;background:#0b101b;color:var(--txt);border:1px solid rgba(148,163,184,.25);border-radius:11px;padding:10px 12px;font-size:13px;outline:none;margin-bottom:8px}
input:focus,select:focus,textarea:focus{border-color:#3b82f6}
.btn{width:100%;padding:11px 14px;border-radius:11px;font-size:13px;font-weight:700;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:6px;border:none;color:#fff;margin-bottom:8px;background:#334155}
.btn-go{background:linear-gradient(135deg,#10b981,#059669)}
.btn-stop{background:linear-gradient(135deg,#ef4444,#dc2626)}
.btn-sec{background:linear-gradient(135deg,#2563eb,#1d4ed8)}
.btn-warn{background:linear-gradient(135deg,#f59e0b,#d97706);color:#0f172a}
.btn-back{background:#1e293b;border:1px solid rgba(255,255,255,.1)}
.log,pre{background:#060a12;color:#38bdf8;font-family:monospace;font-size:11.5px;line-height:1.5;padding:12px;border-radius:12px;border:1px solid rgba(56,189,248,.2);max-height:220px;overflow-y:auto;white-space:pre-wrap;word-break:break-word}
.box-list{background:#0b101b;border:1px solid var(--bdr);border-radius:11px;padding:10px;margin-bottom:10px;max-height:170px;overflow-y:auto;font-size:12px}
.sub{display:none}.sub.act{display:block}

/* Rapikan bar navigasi tab bawah & tombol panduan agar elegan */
button[onclick*="filterTab"], button[onclick*="bukaTab"], .tab-btn {
  background: #162032 !important;
  color: #cbd5e1 !important;
  border: 1px solid rgba(255,255,255,0.1) !important;
  border-radius: 10px !important;
  padding: 8px 6px !important;
  font-size: 11.5px !important;
  font-weight: 700 !important;
  width: auto !important;
  flex: 1 !important;
  margin: 0 !important;
}
button[onclick*="filterTab"].act, button[onclick*="bukaTab"].act, .tab-btn.act {
  background: #1d4ed8 !important;
  color: #ffffff !important;
  border-color: #3b82f6 !important;
}
div:has(> button[onclick*="filterTab"]), div:has(> button[onclick*="bukaTab"]) {
  display: flex !important;
  gap: 6px !important;
  margin-top: 12px !important;
  margin-bottom: 10px !important;
  background: #0b101b !important;
  padding: 6px !important;
  border-radius: 14px !important;
  border: 1px solid rgba(255,255,255,0.08) !important;
}
a[href*="download_panduan"], button[onclick*="download_panduan"] {
  background: #162032 !important;
  color: #93c5fd !important;
  border: 1px solid rgba(59,130,246,0.35) !important;
  border-radius: 12px !important;
  padding: 11px !important;
  font-size: 12.5px !important;
  font-weight: 700 !important;
  display: flex !important;
  justify-content: center !important;
  align-items: center !important;
  text-decoration: none !important;
}

body { padding-bottom: 92px !important; }
.nav-bar {
  position: fixed !important;
  bottom: 12px !important;
  left: 12px !important;
  right: 12px !important;
  z-index: 999 !important;
  max-width: 516px !important;
  margin: 0 auto !important;
  display: flex !important;
  flex-direction: row !important;
  justify-content: space-between !important;
  align-items: center !important;
  gap: 4px !important;
  padding: 6px !important;
  background: rgba(15, 23, 42, 0.92) !important;
  backdrop-filter: blur(20px) !important;
  -webkit-backdrop-filter: blur(20px) !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  border-radius: 20px !important;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.65), inset 0 1px 0 rgba(255, 255, 255, 0.08) !important;
}
.nav-btn {
  flex: 1 !important;
  width: auto !important;
  margin: 0 !important;
  padding: 7px 4px !important;
  background: transparent !important;
  border: none !important;
  border-radius: 14px !important;
  color: #94a3b8 !important;
  font-size: 11px !important;
  font-weight: 700 !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 3px !important;
  transition: all 0.2s ease !important;
  box-shadow: none !important;
}
.nav-btn span:first-child { font-size: 16px !important; line-height: 1 !important; }
.nav-btn.active {
  background: linear-gradient(135deg, rgba(29, 78, 216, 0.85), rgba(37, 99, 235, 0.95)) !important;
  color: #ffffff !important;
  box-shadow: 0 4px 14px rgba(37, 99, 235, 0.45) !important;
}
a[href*="download_panduan"] {
  display: block !important;
  max-width: 540px !important;
  margin: 4px auto 16px auto !important;
  padding: 0 14px !important;
}
a[href*="download_panduan"] button {
  background: rgba(22, 32, 50, 0.9) !important;
  color: #93c5fd !important;
  border: 1px solid rgba(59, 130, 246, 0.35) !important;
  border-radius: 14px !important;
  font-size: 12.5px !important;
  box-shadow: none !important;
}

body { padding-bottom: 92px !important; }
body:has(.sub.act:not(#m0)) a[href*='download_panduan'] { display: none !important; }
a[href*="download_panduan"] {
  position: fixed !important;
  bottom: 82px !important;
  left: 12px !important;
  right: 12px !important;
  z-index: 998 !important;
  max-width: 516px !important;
  margin: 0 auto !important;
  padding: 0 !important;
}
a[href*="download_panduan"] button {
  margin: 0 !important;
  background: rgba(22, 32, 50, 0.95) !important;
  backdrop-filter: blur(16px) !important;
  color: #93c5fd !important;
  border: 1px solid rgba(59, 130, 246, 0.35) !important;
  border-radius: 14px !important;
  padding: 10px 14px !important;
  font-size: 12.5px !important;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.45) !important;
}
.m-no{display:none}.sw-row{display:flex;justify-content:space-between;align-items:center;background:#0f172a;border:1px solid #334155;border-radius:10px;padding:10px 12px;margin:8px 0 6px;font-size:13px;font-weight:600;color:#e2e8f0}.sw{position:relative;display:inline-block;width:44px;height:24px;flex-shrink:0}.sw input{opacity:0;width:0;height:0}.sl{position:absolute;cursor:pointer;inset:0;background:#334155;border-radius:24px;transition:.25s}.sl:before{position:absolute;content:'';height:18px;width:18px;left:3px;bottom:3px;background:#fff;border-radius:50%;transition:.25s}input:checked+.sl{background:#10b981}input:checked+.sl:before{transform:translateX(20px)}body.theme-natal{--bg:#12080c;--card:rgba(36,14,20,.88);--bdr:rgba(251,191,36,.28);--blue:#991b1b;--acc:#15803d;background-image:radial-gradient(circle at top right,rgba(220,38,38,.22),transparent 50%),radial-gradient(circle at bottom left,rgba(21,128,61,.25),transparent 55%)}body.theme-natal .hdr{background:linear-gradient(135deg,#991b1b,#14532d);border-bottom:1px solid rgba(251,191,36,.4)}body.theme-natal .banner-top{border-color:rgba(251,191,36,.45);background:linear-gradient(135deg,rgba(127,29,29,.75),rgba(20,83,45,.75))}body.theme-lebaran{--bg:#061712;--card:rgba(12,38,30,.9);--bdr:rgba(251,191,36,.25);--blue:#047857;--acc:#d97706}body.theme-lebaran .hdr{background:linear-gradient(135deg,#065f46,#b45309)}.snow-wrap{position:fixed;inset:0;pointer-events:none;z-index:99;overflow:hidden;display:none}body.theme-natal .snow-wrap{display:block}.snowflake{position:absolute;top:-20px;color:#fff;opacity:.75;font-size:13px;animation:fall linear infinite}@keyframes fall{to{transform:translateY(105vh) rotate(360deg)}}select.inp, select { background-color:#0f172a !important; color:#f8fafc !important; font-size:13px !important; padding:10px 12px !important; border:1px solid #334155 !important; border-radius:10px !important; max-width:100% !important; }
</style><style>html,body{max-width:100vw!important;overflow-x:hidden!important}#temaVideoWrap,#temaVideoInner{max-width:100%!important;width:100%!important;overflow:hidden!important;box-sizing:border-box!important}#temaVideoInner video,#temaVideoInner img{max-width:100%!important;width:100%!important;height:auto!important;max-height:220px!important;object-fit:cover!important;display:block!important;box-sizing:border-box!important}</style><style>
html, body { min-height: 100vh !important; height: auto !important; background-attachment: fixed !important; background-size: cover !important; }
</style>

<style id="patchUiFix">
/* 1. Background Full Layar Permanen Tanpa Terpotong */
html {
  height: 100% !important;
  background: #12080c !important;
}
body {
  min-height: 100dvh !important;
  background: transparent !important;
  position: relative !important;
  margin: 0 !important;
  padding-bottom: 0 !important;
}
body:not(.theme-natal):not(.theme-lebaran) {
  background: #0d1321 !important;
}
body.theme-natal::before {
  content: "" !important;
  position: fixed !important;
  inset: -60px !important;
  z-index: 0 !important;
  pointer-events: none !important;
  background-color: #12080c !important;
  background-image:
    radial-gradient(circle at 88% 8%, rgba(220, 38, 38, 0.28), transparent 48%),
    radial-gradient(circle at 12% 92%, rgba(21, 128, 61, 0.32), transparent 55%) !important;
}
body.theme-lebaran::before {
  content: "" !important;
  position: fixed !important;
  inset: -60px !important;
  z-index: 0 !important;
  pointer-events: none !important;
  background-color: #061712 !important;
}
.hdr, #layarUtama, #layarLisensi {
  position: relative !important;
  z-index: 2 !important;
}

/* 2. Tinggi Layar Pas (Tanpa Scroll Berlebih) + Pull-to-Refresh Tetap Jalan */
html.lock-scroll,
html.lock-scroll body {
  height: 100dvh !important;
  max-height: 100dvh !important;
  overflow-x: hidden !important;
  overflow-y: auto !important;
  overscroll-behavior-y: auto !important;
}
html:not(.lock-scroll),
html:not(.lock-scroll) body {
  height: auto !important;
  overflow-y: auto !important;
  padding-bottom: 96px !important;
}

/* 3. Posisi Video Pas di Tengah Vertikal pada Tab Auto */
#layarUtama {
  min-height: calc(100dvh - 52px) !important;
  display: flex !important;
  flex-direction: column !important;
}
#m0.sub.act {
  flex: 1 !important;
  display: flex !important;
  flex-direction: column !important;
  padding-bottom: 118px !important;
}
#m0 > .card {
  flex: 1 !important;
  display: flex !important;
  flex-wrap: wrap !important;
  align-content: flex-start !important;
  gap: 12px !important;
  margin-bottom: 0 !important;
}
#m0 > .card > #temaBannerBox,
#m0 > .card > .banner-top {
  flex: 0 0 100% !important;
}
#m0 > .card > button.m-item {
  flex: 0 0 calc(50% - 6px) !important;
}
#temaVideoWrap {
  flex: 0 0 100% !important;
  width: 100% !important;
  margin-top: auto !important;
  margin-bottom: auto !important;
  transform: translateY(10px) !important;
  position: relative !important;
  z-index: 20 !important;
}
#vidTema {
  pointer-events: auto !important;
  touch-action: manipulation !important;
}
</style>
<style>
@keyframes ptgShimmer { 0%{background-position:200% 0} 100%{background-position:-200% 0} }
@keyframes ptgPulse { 0%,100%{opacity:1} 50%{opacity:.55} }
.ptg-prog-fill {
  height:100%; border-radius:99px; transition:width .35s cubic-bezier(.22,1,.36,1);
  background-size:200% 100%; animation:ptgShimmer 1.4s linear infinite;
}
.ptg-blink { animation:ptgPulse 1.1s ease-in-out infinite; }
</style>
</head><body>
<div class="hdr"><b>⚡ PETONG DC v7.0.50</b><span class="badge" id="sewaBadge">Memuat...</span></div>
<div id="layarLoading" style="position:fixed;inset:0;background:#080d18;z-index:9999;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:24px;text-align:center">
  <div style="font-size:36px;animation:pulseLoad 1.2s infinite ease-in-out;margin-bottom:8px">⚡</div>
  <div style="font-size:16px;font-weight:800;color:#f8fafc;letter-spacing:.5px">PETONG DC v7.0.50</div>
  <div id="ldPct" style="font-size:20px;font-weight:800;color:#38bdf8;margin-top:14px;font-family:monospace">0%</div>
  <div style="width:82%;max-width:290px;height:8px;background:#1e293b;border-radius:99px;overflow:hidden;margin:8px 0 10px;border:1px solid #334155">
    <div id="ldBar" style="width:0%;height:100%;background:linear-gradient(90deg,#2563eb,#38bdf8,#10b981);transition:width .25s ease"></div>
  </div>
  <div id="ldStep" style="font-size:12px;color:#e2e8f0;font-weight:600">Menghubungkan ke layanan lokal...</div>
  <div id="ldHint" style="font-size:11px;color:#94a3b8;margin-top:6px;max-width:300px;line-height:1.45">Menyiapkan komponen aplikasi...</div>
  <button id="ldRetryBtn" onclick="window._ldForcePass=true;document.getElementById('layarLoading').style.display='none';" style="display:none;margin-top:16px;background:#1e293b;color:#38bdf8;border:1px solid #3b82f6;border-radius:10px;padding:8px 16px;font-size:12px;font-weight:700">Lanjutkan ke Aplikasi ➔</button>
  <style>@keyframes pulseLoad{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.15);opacity:.65}}</style>
</div>
<div id="layarLisensi" style="display:none"><div class="card">
  <h3 style="margin:0 0 8px;color:#fbbf24">🔐 Aktivasi Lisensi Petong DC</h3><p id="lisInfo" style="font-size:13px;color:#cbd5e1"></p>
  <input type="text" id="devIdBox" readonly style="color:#fbbf24;font-weight:bold;text-align:center">
  <button class="btn btn-sec" onclick="salinDev()">📋 Salin Device ID</button><textarea id="tknLisInput" rows="3"></textarea>
  <button class="btn btn-go" onclick="kirimAktivasi()">✔ AKTIVASI SEKARANG</button><p id="adminInfo" style="font-size:12px;color:#94a3b8;margin-top:10px;text-align:center"></p>
</div></div>
<div id="snowWrap" class="snow-wrap"></div><div id="layarUtama">
  <div id="m0" class="sub act"><div class="card">
    <div id="temaBannerBox" style="display:none;grid-column:1 / -1;border-radius:16px;overflow:hidden;border:1px solid rgba(251,191,36,.4);position:relative;box-shadow:0 6px 20px rgba(0,0,0,.35)"><img id="temaBannerImg" src="" style="width:100%;max-height:135px;object-fit:cover;display:none"><div id="temaBannerCard" style="background:linear-gradient(135deg,#7f1d1d,#14532d);padding:12px 14px;display:flex;align-items:center;justify-content:space-between"><div><div style="font-size:13px;font-weight:800;color:#fde047">🎄 WINTERFEST × GROWTOPIA EDITION 🎁</div><div style="font-size:11px;color:#f8fafc;margin-top:2px">Selamat Natal & Tahun Baru! Semoga profit WL/DL melimpah ❄️</div></div><div style="font-size:28px">🎅</div></div></div><div class="banner-top">
      <div><div class="bt-title">Pusat Kontrol Petong DC</div><div class="bt-sub">Token: <b id="statTk" style="color:#38bdf8">0</b> • Ch Siap: <b id="statCh" style="color:#34d399">0</b> • Auto-Post: <b id="statRun" style="color:#f87171">OFF</b></div></div>
      <div class="bt-ico">🛠️</div>
    </div>
    <button class="m-item" onclick="bukaSub('m1')"><span><span class="m-no">[1]</span> 🚀 Mulai / Hentikan Auto-Post</span><span class="m-st" id="bdRun">OFF</span></button>
    <button class="m-item" onclick="bukaSub('m2')"><span><span class="m-no">[2]</span> 🔑 Kelola Token & Pemetaan Channel</span><span class="m-st">Sub-Menu ➔</span></button>
    <button class="m-item" onclick="bukaSub('m3')"><span><span class="m-no">[3]</span> 📝 Kelola File & Isi Pesan (.txt)</span><span class="m-st">Sub-Menu ➔</span></button>
    <button class="m-item" onclick="bukaSub('m4')"><span><span class="m-no">[4]</span> ⏱️ Atur Waktu Delay Antar Pesan</span><span class="m-st" id="bdDelay">30d</span></button>
    <button class="m-item" onclick="togCepat('auto_jitter')"><span><span class="m-no">[5]</span> 🎲 Auto-Jitter Acak (+1..5d)</span><span class="m-st" id="bdJit">ON</span></button>
    <button class="m-item" onclick="bukaSub('m6')"><span><span class="m-no">[6]</span> 🔄 Auto Variasi Pesan (Spintax)</span><span class="m-st" id="bdVar">ON</span></button>
    <button class="m-item" onclick="togCepat('hapus_pesan_lama')"><span><span class="m-no">[7]</span> 🗑️ Auto Hapus Pesan Lama</span><span class="m-st" id="bdDel">OFF</span></button>
    <button class="m-item" onclick="togCepat('smart_clean')"><span><span class="m-no">[8]</span> 🛡️ Anti-Double Post (Smart Clean)</span><span class="m-st" id="bdSmart">ON</span></button>
    <button class="m-item" onclick="bukaSub('m9')"><span><span class="m-no">[9]</span> 🔍 Vend Finder (Cari Harga & World)</span><span class="m-st">Sub-Menu ➔</span></button>
    <button class="m-item" onclick="bukaSub('m10')"><span><span class="m-no">[10]</span> 💾 Backup, Restore & Info Lisensi</span><span class="m-st">Sub-Menu ➔</span></button>
    <button class="m-item" onclick="bukaSub('m11')"><span><span class="m-no">[11]</span> 🎣 Auto Catcher, Auto-Reply & DM</span><span class="m-st" id="bdCatch">OFF</span></button>
    <button class="m-item" onclick="bukaSub('m12')"><span><span class="m-no">[12]</span> 🎯 Vend Sniper & Price Alert</span><span class="m-st" id="bdSnip">OFF</span></button>
    <button class="m-item" onclick="bukaSub('m13')"><span><span class="m-no">[13]</span> ☕ Human Break (Istirahat Alami)</span><span class="m-st" id="bdHB">ON</span></button>
    <button class="m-item" onclick="bukaSub('m14')"><span><span class="m-no">[14]</span> 🩹 Auto-Fix Format (Anti-Mod)</span><span class="m-st" id="bdFix">OFF</span></button>
    <button class="m-item" onclick="setDefaultAman()"><span><span class="m-no">[15]</span> 🔄 Reset ke Setingan Default Aman</span><span class="m-st">Reset</span></button><button class="m-item" id="btnBgmGuard" onclick="toggleBgm()"><span><span class="m-no">[16]</span> 🎵 Backsound Aplikasi</span><span class="m-st st-on" id="bdBgm">ON</span></button>
    <div id="temaVideoWrap" style="display:none;grid-column:1 / -1;margin-top:12px;padding:8px;background:var(--card);border:1px solid var(--bdr);border-radius:16px;box-shadow:0 8px 24px rgba(0,0,0,.35)"><div id="temaVideoInner"></div></div>
  </div></div>
  <div id="m1" class="sub"><div class="card"><b>🚀 PANEL PROSES AUTO-POST</b><div class="row"><div><span class="lbl">Server:</span><select id="srvFilter"><option value="">🌐 Keduanya</option><option value="01_">🦖 Nemo</option><option value="02_">🦉 iHemo</option></select></div><div><span class="lbl">Token:</span><input type="text" id="tkFilter" placeholder="cth: 1,2"></div></div><button id="btnRun" class="btn btn-go" onclick="toggleRun()">▶ MULAI AUTO-POST</button><div class="row"><button class="btn btn-sec" onclick="lihatGagal()">📋 Log Gagal</button><button class="btn btn-warn" onclick="resetJadwal()">⏱️ Reset Jadwal</button></div><div class="row"><button id="btnSrvNemo" class="btn btn-go" onclick="togSrvPerm('01_')">🟢 Nemo: ON</button><button id="btnSrvIhemo" class="btn btn-go" onclick="togSrvPerm('02_')">🟢 iHemo: ON</button></div><div class="log" id="logBox" style="height:auto;min-height:170px;max-height:none;overflow-y:visible;border:1.5px solid #22d3ee;background:#060b14;box-shadow:0 0 12px rgba(34,211,238,.18)">[READY]</div><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m2" class="sub"><div class="card"><b>🔑 TOKEN & PEMETAAN</b>
    <div style="background:rgba(15,23,42,.55);border:1px solid #334155;border-radius:10px;padding:10px;margin-top:8px">
      <span class="lbl" style="margin-top:0">Tambah Token Discord Baru:</span>
      <input type="text" id="inputTambahTk" placeholder="Tempel token di sini..." style="margin-top:5px">
      <div class="row" style="margin-top:6px">
        <button class="btn btn-go" style="margin-top:0" onclick="tambahTokenBaru()">＋ Tambah Token</button>
        <button class="btn btn-sec" style="margin-top:0" onclick="cekTokenMati()">🩺 Cek 401</button>
      </div>
    </div>
    <textarea id="tokensArea" style="display:none"></textarea>
    <div class="box-list" id="listTokenStatus" style="margin-top:8px">Memuat...</div><hr style="border-color:#334155;margin:10px 0"><b>📋 Pemetaan Token Selektif</b>
    <div class="row">
      <div><span class="lbl">Server:</span><select id="mapSrv" onchange="filterMapSrv()"><option value="">🌐 Semua Server</option><option value="01_">🦖 The Lost Nemo</option><option value="02_">🦉 iHemo's Legacy</option></select></div>
      <div><span class="lbl">Kategori (Channel):</span><select id="mapKat" onchange="renderMapSub()"><option value="">🌐 Semua Kategori</option></select></div>
    </div>
    <button class="btn btn-sec" style="padding:7px;font-size:12px" onclick="toggleCentangSemuaMap()">☑️ Centang / Batal Semua Sub-Channel</button>
    <div class="box-list" id="boxMapCh" style="max-height:150px">Memuat...</div>
    <div class="row"><div><select id="selTkVal" class="sel-tk-aktif"><option value="1">[#01] Token #1</option></select></div><div><button class="btn btn-go" style="margin-top:5px" onclick="petakanTerpilih()">🔑 Terapkan</button></div></div><hr style="border-color:#334155;margin:10px 0"><b>⚡ Jeda & Token Massal (Semua / Kategori)</b><div class="row"><div><span class="lbl">Server:</span><select id="massSrv" onchange="isiKatMassal()"><option value="">🌐 Semua Server</option><option value="01_">🦖 Nemo</option><option value="02_">🦉 iHemo</option></select></div><div><span class="lbl">Kategori:</span><select id="massKat"><option value="">🌐 Semua Kategori</option></select></div></div><div class="row"><div><input type="number" id="massJeda" value="30"><button class="btn btn-sec" onclick="setJedaMassal()">⏱️ Set Jeda</button></div><div><select id="massTk" class="sel-tk-aktif"><option value="1">[#01] Token #1</option></select><button class="btn btn-sec" onclick="setTkMassal()">🔑 Set Token</button></div></div><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m3" class="sub"><div class="card"><b>📝 KELOLA FILE & PESAN</b><span class="lbl">[1] Pilih Server:</span>
    <select id="pilihSrv" onchange="ubahSrvPesan()"><option value="01_">🦖 The Lost Nemo</option><option value="02_">🦉 iHemo's Legacy</option></select>
    <span class="lbl">[2] Pilih Kategori:</span>
    <select id="pilihKat" onchange="ubahKatPesan()"></select>
    <span class="lbl">[3] Pilih Sub-Kategori (File Channel):</span>
    <select id="pilihFile" onchange="muatIsiPesan()"></select><textarea id="isiPesan" rows="4" placeholder="Ketuk di sini untuk menulis atau membaca pesan panjang..." onfocus="this.rows=13;this.style.fontSize='13.5px';this.style.lineHeight='1.5';" onblur="this.rows=4;this.style.fontSize='';this.style.lineHeight='';"></textarea><div class="row"><div><span class="lbl">Channel ID:</span><input type="text" id="cidInput"></div><div><span class="lbl">Jeda (d):</span><input type="number" id="jedaInput" value="0"></div></div><span class="lbl">Token Ke-:</span><select id="tkKeInput" class="sel-tk-aktif"><option value="1">[#01] Token #1</option></select><div class="row"><button class="btn btn-go" onclick="simpanPesan()">💾 Simpan</button><button class="btn btn-stop" onclick="hapusCidFile()">🗑️ Hapus ChID</button></div><hr style="border-color:#334155;margin:10px 0"><b>🎟️ Impor Voucher CHID</b><div style="margin-bottom:8px"><select id="srvChid" class="inp" onchange="cekPilihSrvChid()"><option value="">-- Pilih Server Target Dulu --</option><option value="1">🦖 Server 1 (The Lost Nemo)</option><option value="2">👹 Server 2 (iHemo Legacy)</option><option value="3">🌐 Kedua Server (Nemo & iHemo)</option></select></div>
<textarea id="vchChid" disabled rows="2" placeholder="Untuk mengisi auto seluruh Channel ID silahkan hub owner 081808442098"></textarea><button id="btnTerapkanVch" class="btn btn-go" onclick="imporChid()" disabled style="opacity:0.5">🎟️ Terapkan Voucher</button><hr style="border-color:#334155;margin:10px 0"><b>🔄 Salin & Duplikasi Isi Pesan</b><div style="font-size:11px;color:#94a3b8;margin:4px 0 6px;line-height:1.4">Salin teks iklan antar-server (Nemo ↔ iHemo) untuk nama channel yang sama, atau bersihkan duplikat file & Channel ID:</div><select id="modeSalinSrv"><option value="0">Mode: Isi Channel yang Masih Kosong Saja</option><option value="1">Mode: Timpa Semua Isi Pesan</option></select><div class="row"><button class="btn btn-sec" onclick="salinSrv(1)">Nemo ➔ iHemo</button><button class="btn btn-sec" onclick="salinSrv(2)">iHemo ➔ Nemo</button></div><div class="row"><button class="btn btn-warn" onclick="bersihDuplikat()">🧹 Hapus Duplikat File</button><button class="btn btn-stop" onclick="hapusChidDuplikat()">🧹 Hapus ChID Duplikat</button></div><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m4" class="sub"><div class="card"><b>⏱️ WAKTU DELAY</b><input type="number" id="jedaGlobal" value="30"><button class="btn btn-go" onclick="simpanDelaySaja()">💾 Simpan Delay</button><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m6" class="sub"><div class="card"><b>🔄 VARIASI PESAN</b><button id="btnTogVar" class="btn btn-go" onclick="togCepat('auto_variasi_pesan')">🟢 Variasi Pesan: ON</button><span class="lbl">Header World:</span><input type="text" id="fvHW" value="⚡ **{TAG} {PROMO} AT {WORLD} !!** ⚡"><span class="lbl">Footer World:</span><input type="text" id="fvFW" value="🚪 **{LOC} {WORLD}**"><span class="lbl">Header DM:</span><input type="text" id="fvHD" value="⚡ **{TAG} {PROMO} !!** ⚡"><span class="lbl">Footer DM:</span><input type="text" id="fvFD" value="📩 **{DM} @{USER}**"><div class="row"><div><span class="lbl">Tag:</span><input type="text" id="fmtTag" value="WTS|SELL|JUAL"></div><div><span class="lbl">Promo:</span><input type="text" id="fmtPromo" value="FAST|CHEAP|MURAH"></div></div><div class="row"><div><span class="lbl">Lokasi:</span><input type="text" id="fmtLoc" value="SELL AT|WTS IN|VEND AT"></div><div><span class="lbl">DM:</span><input type="text" id="fmtDm" value="PM|DM|MSG"></div></div><div class="row"><button class="btn btn-go" onclick="simpanVariasiFull(false)">💾 Simpan</button><button class="btn btn-warn" onclick="simpanVariasiFull(true)">🔄 Reset</button></div><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m9" class="sub"><div class="card"><b>🔍 VEND FINDER</b><button id="btnToggleFormVF" class="btn btn-sec" style="display:none;padding:7px;font-size:12px;margin-top:6px" onclick="toggleFormVF(true)">🔼 Ubah Pencarian / Filter</button><div id="wrapFormVF"><div id="boxRiwayatVF" style="margin:6px 0;font-size:12px"></div><div class="row"><div><span class="lbl">[1] Mode:</span><select id="vfMode"><option value="SELL">SELL / WTS</option><option value="BUY">BUY / WTB</option><option value="ALL">SEMUA</option></select></div><div><span class="lbl">[2] Server:</span><select id="vfSrv"><option value="">🌐 Semua</option><option value="01_">🦖 Nemo</option><option value="02_">🦉 iHemo</option></select></div></div><div class="row"><div style="flex:2"><span class="lbl">[3] Item:</span><input type="text" id="vfItem" placeholder="cth: Magplant"></div><div style="flex:1"><span class="lbl">[4] Hal:</span><input type="number" id="vfHal" value="3"></div></div><button class="btn btn-go" onclick="cariVendFull()">🔍 Cari Harga</button></div><div class="log" id="boxVF" style="height:auto;min-height:220px;max-height:none;overflow-y:visible;line-height:1.45">Hasil muncul di sini...</div><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m10" class="sub"><div class="card"><b>💾 BACKUP & LISENSI</b><div class="row"><button class="btn btn-go" onclick="buatBackup()">💾 Backup ZIP</button><button class="btn btn-warn" onclick="pulihBackup()">♻️ Restore</button></div><hr style="border-color:#334155;margin:10px 0"><input type="text" id="devIdTab" readonly style="color:#fbbf24;font-weight:bold"><textarea id="tknPerpanjang" rows="2" placeholder="Voucher perpanjang..."></textarea><button class="btn btn-sec" onclick="perpanjangVoucher()">🔄 Perpanjang</button><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m11" class="sub"><div class="card"><b>🎣 CATCHER & DM</b><div class="sw-row"><span>🎣 Auto Catcher</span><label class="sw"><input type="checkbox" id="chkCatcherOn"><span class="sl"></span></label></div><input type="text" id="whCatcherUrl" placeholder="Webhook URL"><div class="row"><div><input type="number" id="ivCatcher" value="15"></div><div><input type="text" id="tkCatcher" placeholder="Filter Token"></div></div><button class="btn btn-sec" onclick="tesWebhookCatcher()">🧪 Tes Notif</button><hr style="border-color:#334155;margin:10px 0"><div class="sw-row"><span>💬 Auto-Reply DM</span><label class="sw"><input type="checkbox" id="chkArOn"><span class="sl"></span></label></div><input type="text" id="dmReplyTxt" placeholder="Teks balasan..."><div class="row"><div><input type="text" id="arKeywords" placeholder="Keywords"></div><div><input type="number" id="arCooldown" value="5"></div></div><hr style="border-color:#334155;margin:10px 0"><div class="sw-row"><span>📲 Remote Control DM</span><label class="sw"><input type="checkbox" id="chkRcOn"><span class="sl"></span></label></div><input type="text" id="rcOwnerId" placeholder="Discord User ID"><button class="btn btn-go" onclick="simpanCatcherFull()">💾 Simpan Pengaturan DM</button><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m12" class="sub"><div class="card"><b>🎯 VEND SNIPER</b><button id="btnSniperRun" class="btn btn-stop" onclick="toggleSniper()">🔴 [1] Live Radar Sniper: OFF (Klik untuk Mulai)</button><div class="log" id="boxRadarLog" style="height:120px">[RADAR]</div><div class="row"><div><input type="text" id="wlItem" placeholder="Item"></div><div><input type="number" id="wlHarga" placeholder="Max WL"></div></div><button class="btn btn-go" onclick="tambahWL()">➕ Watchlist</button><div class="box-list" id="boxWL"></div><div class="row"><div><input type="text" id="blKata" placeholder="Blacklist"></div><div style="flex:0 0 85px"><button class="btn btn-sec" style="margin-top:5px" onclick="tambahBL()">🚫 Ban</button></div></div><div class="box-list" id="boxBL"></div><button class="btn btn-warn" onclick="hapusWLBL()">🗑️ Kosongkan</button><hr style="border-color:#334155;margin:10px 0"><div class="row"><div><span class="lbl">Token (0/-):</span><select id="snToken"><option value="-">[-] Lepas / Kosongkan Token</option><option value="0">[0] Rotasi Token Bebas</option></select></div><div><span class="lbl">Interval:</span><input type="number" id="snInterval" value="8"></div></div><input type="text" id="snWebhook" placeholder="Webhook Sniper"><label style="font-size:13px;display:block;margin-top:6px"><input type="checkbox" id="snAutoCopy" checked style="width:auto"> Auto-Copy World</label><button class="btn btn-go" onclick="simpanSniperCfg()">💾 Simpan Sniper</button><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m13" class="sub"><div class="card"><b>☕ HUMAN BREAK</b><button id="btnTogHB" class="btn btn-go" onclick="togCepat('human_break_aktif')">🟢 Human Break: ON</button><div class="row"><div><span class="lbl">Min Pesan:</span><input type="number" id="hbMinP" value="15"></div><div><span class="lbl">Max Pesan:</span><input type="number" id="hbMaxP" value="25"></div></div><div class="row"><div><span class="lbl">Min Istirahat:</span><input type="number" id="hbMinD" value="60"></div><div><span class="lbl">Max Istirahat:</span><input type="number" id="hbMaxD" value="180"></div></div><button class="btn btn-go" onclick="simpanHB()">💾 Simpan</button><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="m14" class="sub"><div class="card"><b>🩹 AUTO-FIX FORMAT</b><button id="btnTogFix" class="btn btn-stop" onclick="togCepat('auto_fix_format')">🔴 Auto-Fix Format: OFF</button><div class="row"><div><span class="lbl">Max Baris:</span><input type="number" id="fixMaxB" value="9"></div><div><span class="lbl">Pemisah:</span><input type="text" id="fixPem" value="|"></div></div><label style="font-size:13px;display:block;margin-top:8px"><input type="checkbox" id="chkFixFile" style="width:auto"> Timpa Permanen ke File</label><button class="btn btn-go" onclick="simpanAutofix()">💾 Simpan</button><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
  <div id="mDonasi" class="sub"><div class="card"><b>💝 DUKUNGAN & DONASI PENGEMBANGAN</b><p style="font-size:12px;color:#cbd5e1;line-height:1.5;margin:8px 0">Terima kasih telah menggunakan <b>Petong Auto-Post Discord</b>. Dukungan Anda sangat membantu biaya server, pemeliharaan, dan pembaruan fitur rutin.</p><div style="background:#0f172a;border:1px solid #334155;border-radius:10px;padding:12px;margin:8px 0"><div style="font-size:11px;color:#94a3b8;margin-bottom:4px">🌍 World Donasi Growtopia:</div><div style="display:flex;justify-content:space-between;align-items:center"><b style="color:#fbbf24;font-size:14px" id="donWorld">PETONGDONATE</b><button class="btn btn-sec" style="width:auto;padding:5px 10px;margin:0;font-size:11px" onclick="navigator.clipboard?.writeText(document.getElementById('donWorld').innerText);tampilPopupModern(true,'Disalin','World donasi berhasil disalin!')">📋 Salin</button></div><hr style="border-color:#1e293b;margin:10px 0"><div style="font-size:11px;color:#94a3b8;margin-bottom:4px">📱 Info Owner / E-Wallet / Konfirmasi:</div><div style="display:flex;justify-content:space-between;align-items:center"><b style="color:#38bdf8;font-size:14px" id="donWa">081808442098</b><button class="btn btn-sec" style="width:auto;padding:5px 10px;margin:0;font-size:11px" onclick="navigator.clipboard?.writeText(document.getElementById('donWa').innerText);tampilPopupModern(true,'Disalin','Nomor kontak berhasil disalin!')">📋 Salin</button></div><div style="text-align:center;margin-top:12px;padding-top:10px;border-top:1px dashed #334155"><div style="font-size:11px;color:#94a3b8;margin-bottom:6px">📷 Scan QR Code E-Wallet / QRIS:</div><img id="donQrImg" src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=081808442098" data-qr="" alt="QR Donasi" style="width:170px;height:170px;display:inline-block;object-fit:contain;background:#fff;padding:6px;border-radius:10px;border:2px solid #38bdf8"></div></div><hr style="border-color:#334155;margin:12px 0"><button class="btn btn-back" style="margin-bottom:0" onclick="bukaSub('m0')">🔙 Kembali ke Menu Utama</button></div></div>
</div>
<div id="petongModal" style="display:none;position:fixed;inset:0;background:rgba(2,6,23,.85);backdrop-filter:blur(6px);z-index:99999;align-items:center;justify-content:center;padding:18px">
  <div style="background:linear-gradient(145deg,#0f172a,#1e293b);border:1px solid #38bdf8;border-radius:18px;max-width:350px;width:100%;padding:22px 18px;text-align:center;box-shadow:0 20px 45px rgba(0,0,0,.75)">
    <div id="pmIcon" style="font-size:40px;margin-bottom:8px">✅</div>
    <h3 id="pmTitle" style="margin:0 0 8px;color:#f8fafc;font-size:17px;font-weight:700">Berhasil</h3>
    <p id="pmMsg" style="margin:0 0 18px;color:#cbd5e1;font-size:13px;line-height:1.5;white-space:pre-line;word-break:break-word;overflow-wrap:anywhere"></p>
    <div id="pmBtns" style="display:flex;gap:10px">
      <button id="pmCancel" class="btn btn-sec" style="display:none;margin:0;flex:1" onclick="tutupPopupModern(false)">Batal</button>
      <button id="pmOk" class="btn btn-go" style="margin:0;flex:1" onclick="tutupPopupModern(true)">OK, Mengerti</button>
    </div>
  </div>
</div>
<script>
let _curTema='';let _curVid='';
function applyVideoTema(v){
  v=(v||'').trim();
  let wrap=document.getElementById('temaVideoWrap'), inner=document.getElementById('temaVideoInner');
  if(!wrap||!inner)return;
  if(!v||!v.startsWith('http')){wrap.style.display='none';inner.innerHTML='';_curVid='';return;}
  if(_curVid!==v){
    _curVid=v;
    let yt=v.match(/(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|shorts\/|embed\/))([a-zA-Z0-9_-]{6,})/);
    if(yt){
      inner.innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${yt[1]}?rel=0" style="width:100%;height:205px;border:none;border-radius:11px;display:block" allow="autoplay;encrypted-media" allowfullscreen></iframe>`;
    }else if(/\.(jpg|jpeg|png|webp|gif)(\?|$)/i.test(v)){
      inner.innerHTML=`<img src="/api/tema_video?v=${encodeURIComponent(v)}" style="width:100%;height:205px;aspect-ratio:16/9;object-fit:cover;border-radius:11px;display:block;background:#000">`;
    }else{
      inner.innerHTML=`<video id="vidTema" src="/api/tema_video?v=${encodeURIComponent(v)}" controls autoplay loop muted playsinline onseeking="if(this.currentTime>0.5)this.dataset.targetSeek=this.currentTime;" onplay="if(this.dataset.targetSeek){let t=parseFloat(this.dataset.targetSeek);this.dataset.targetSeek=\"\";if(Math.abs(this.currentTime-t)>1.5)this.currentTime=t;}if(!this.muted&&this.volume>0&&window._pauseBgmForVid)window._pauseBgmForVid();" onvolumechange="if(!this.muted&&this.volume>0){if(window._pauseBgmForVid)window._pauseBgmForVid();}else{if(window._resumeBgmFromVid)window._resumeBgmFromVid();}" onclick="if(this.muted){this.muted=false;this.volume=1;}" style="width:100%;height:205px;aspect-ratio:16/9;object-fit:cover;border-radius:11px;display:block;background:#000"></video>`;
    }
  }
  let _showV=(!window._activeTab||window._activeTab==='post');
  wrap.style.display=_showV?'block':'none';
  let _vEl=document.getElementById('vidTema');
  if(_vEl){
    if(_showV){
      if(_vEl.paused)_vEl.play().catch(()=>{});
      if(!_vEl.muted&&_vEl.volume>0&&window._pauseBgmForVid)window._pauseBgmForVid();
    }else{
      if(!_vEl.paused)_vEl.pause();
      if(window._resumeBgmFromVid)window._resumeBgmFromVid();
    }
  }
}
function applyTema(t,bg){t=(t||'default').toLowerCase();if(_curTema!==t){_curTema=t;document.body.classList.remove('theme-natal','theme-lebaran');if(t==='natal'||t==='lebaran')document.body.classList.add('theme-'+t);let sw=document.getElementById('snowWrap');if(sw&&t==='natal'&&!sw.innerHTML){let h='';for(let i=0;i<18;i++){let l=Math.round(Math.random()*98),d=(5+Math.random()*6).toFixed(1),dl=(Math.random()*5).toFixed(1),sz=10+Math.round(Math.random()*8);h+=`<span class='snowflake' style='left:${l}%;animation-duration:${d}s;animation-delay:-${dl}s;font-size:${sz}px'>❄</span>`;}sw.innerHTML=h;}let tb=document.getElementById('temaBannerBox');if(tb)tb.style.display=(t==='natal'?'block':'none');}if(bg&&bg.startsWith('http')&&window._curBgUrl!==bg){window._curBgUrl=bg;document.body.style.backgroundImage=`linear-gradient(rgba(10,14,24,.78),rgba(10,14,24,.88)),url('${bg}')`;document.body.style.backgroundSize='cover';document.body.style.backgroundAttachment='fixed';let bi=document.getElementById('temaBannerImg');if(bi){bi.src=bg;bi.style.display='block';}}}let gagalText="", firstLoad=true, _stP={}, _modeGagal=false;
async function api(p, d={}){let r=await fetch(p,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}); return await r.json();}
function bukaSub(id){document.querySelectorAll('.sub').forEach(s=>s.classList.remove('act'));document.getElementById(id).classList.add('act');if(id==='m1'){cekSaklarSrv();}if(id==='m2'){isiDropdownTokenAktif();muatStatusToken();muatPemetaan();if(!_allFiles.length)muatDaftarFile().then(isiKatMassal);else isiKatMassal();}if(id==='m3'){isiDropdownTokenAktif();isiDropdownTokenAktif();muatDaftarFile();setTimeout(segarkanPesan,300);}if(id==='m9'){muatRiwayatVF();}if(id==='m12'){isiDropdownTokenAktif();muatSniper();muatRadarLog();}}
function setBadge(id, on){let el=document.getElementById(id);if(!el)return;el.innerText=on?'ON':'OFF';el.className='m-st '+(on?'st-on':'st-off');}
window._ldProg = window._ldProg || 0;
window._ldTry = window._ldTry || 0;
function setLdUi(pct, step, hint, showBtn=false){
  let p = Math.min(100, Math.max(window._ldProg, pct));
  window._ldProg = p;
  let elP = document.getElementById('ldPct'), elB = document.getElementById('ldBar'), elS = document.getElementById('ldStep'), elH = document.getElementById('ldHint'), elBtn = document.getElementById('ldRetryBtn');
  if(elP) elP.innerText = p + '%';
  if(elB) elB.style.width = p + '%';
  if(elS && step) elS.innerText = step;
  if(elH && hint !== undefined) elH.innerText = hint;
  if(elBtn && showBtn) elBtn.style.display = 'inline-block';
}
async function refresh(){
  let ldScr = document.getElementById('layarLoading');
  let ldAktif = ldScr && ldScr.style.display !== 'none' && !window._ldForcePass;
  if(ldAktif){
    window._ldTry++;
    if(window._ldTry === 1) setLdUi(25, 'Menghubungkan ke server lokal...', 'Meminta data status & konfigurasi awal...');
    else if(window._ldTry <= 3) setLdUi(45, 'Memeriksa lisensi & server...', 'Sinkronisasi data promo / lisensi sedang berjalan...');
    else setLdUi(65, 'Menunggu respons server...', 'Koneksi agak lambat atau data belum siap. Anda bisa menunggu atau ketuk tombol di bawah.', true);
  }
  try{
    let s=await api('/api/status');
    if(!s || typeof s !== 'object'){
      if(ldAktif) setLdUi(50, 'Data status kosong', 'Server merespons tanpa data JSON. Mencoba ulang otomatis...', window._ldTry >= 3);
      setTimeout(refresh, 500);
      return;
    }
    if(!s.lis_status){
      if(ldAktif) setLdUi(70, 'Menunggu status lisensi...', 'Data lisensi belum terbaca (' + (s.msg || 'inisialisasi') + '). Mencoba ulang...', window._ldTry >= 3);
      setTimeout(refresh, 500);
      return;
    }
    if(ldAktif && !window._ldDone){window._ldDone=true;
      setLdUi(100, 'Selesai! Membuka aplikasi...', 'Semua data berhasil dimuat.');
      setTimeout(()=>{ if(ldScr) ldScr.style.display='none'; }, 550);
    }
    gagalText=s.gagal||"";
    if(s.lis_status!=="OK"){document.getElementById('layarLisensi').style.display='block';document.getElementById('layarUtama').style.display='none';document.getElementById('sewaBadge').innerText=s.lis_status||'TERKUNCI';document.getElementById('lisInfo').innerText=s.lis_msg||'Silakan aktivasi lisensi terlebih dahulu.';document.getElementById('devIdBox').value=s.dev_id||'-';document.getElementById('adminInfo').innerText="Admin: "+(s.admin||'@petong');return;}
    document.getElementById('layarLisensi').style.display='none';document.getElementById('layarUtama').style.display='block';
    document.getElementById('sewaBadge').innerText=s.lis_msg.split(' ').slice(0,4).join(' ');
    document.getElementById('statTk').innerText=s.jml_token;document.getElementById('statCh').innerText=s.jml_ch;
    document.getElementById('statRun').innerText=s.aktif?'ON':'OFF';document.getElementById('statRun').style.color=s.aktif?'#34d399':'#f87171';
    let bdr=document.getElementById("bdRun");if(bdr){bdr.innerText=s.aktif?"ON":"OFF";bdr.style.color=s.aktif?"#34d399":"#f87171";bdr.style.background=s.aktif?"rgba(16,185,129,.18)":"";bdr.style.borderColor=s.aktif?"rgba(52,211,153,.4)":"";}
    let br=document.getElementById('btnRun');
    if(br){br.className=s.aktif?'btn btn-stop':'btn btn-go';br.innerText=s.aktif?'⏹ HENTIKAN AUTO-POST':'▶ MULAI AUTO-POST';}
    let lb=document.getElementById('logBox');
    if(lb && !_modeGagal){
      if(s.log_data && s.log_data.items && s.log_data.items.length){
        let ld=s.log_data;
        let fmtT=(d)=>`<span class="cd-item" data-end="${Date.now()+d*1000}">${[Math.floor(d/3600),Math.floor((d%3600)/60),d%60].map(v=>String(v).padStart(2,'0')).join(':')}</span>`;
        let isSending=!!(ld.aktif_msg && ld.aktif_msg.includes('Sedang mengirim'));
        let rows=ld.items.map((it,idx)=>{
          let noStr=it.no||String(idx+1).padStart(2,'0');
          let isP=it.st==='proses';
          let star=it.is_next?'*':' ';
          let stHtml='';
          if(it.st==='mati'){stHtml=`<span style="color:#ef4444;font-weight:bold">✖ ${escH(it.err||'Token Mati')}${star}</span>`;}
          else if(isP){stHtml=`<span style="color:#fbbf24;font-weight:bold">🚀 Mengirim...${star}</span>`;}
          else if(it.sisa>0){
            let isDc=(it.j_tipe==='dc'||it.st==='limit'||it.last_st==='limit');
            let colJ=isDc?'#f87171':'#34d399';
            let lblJ=isDc?'Jeda DC':'Jeda File';
            stHtml=`<span style="color:${colJ};font-weight:600">${fmtT(it.sisa)} ${lblJ}${star}</span>`;
          }else if(it.st==='gagal'){stHtml=`<span style="color:#f87171">✖ Gagal${star}</span>`;}
          else{stHtml=`<span style="color:#38bdf8;font-weight:600">✔ Siap Kirim${star}</span>`;}
          let srvIco=it.srv==='01_'?'🦖':(it.srv==='02_'?'🦉':'•');
          return `<div class="${isP?'row-sending':''}" style="display:flex;align-items:center;justify-content:space-between;gap:6px;font-family:monospace;font-size:11.5px;line-height:1.6;padding:1px 3px;${isP?'background:rgba(251,191,36,.14);border-radius:4px;':''}"><div style="min-width:0;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap"><span style="color:#38bdf8;font-weight:bold">${noStr}.</span> <span style="color:#94a3b8">[${it.tk}]</span> ${srvIco} <span style="color:#f8fafc">${escH((it.nama||'').trim())}</span></div><div style="flex-shrink:0;white-space:nowrap">${stHtml}</div></div>`;
        }).join('');
        
