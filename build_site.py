#!/usr/bin/env python3
"""Markdown rehberini tek dosyalık GitHub Pages sitesine dönüştürür."""
import json
import pathlib

# Script'in bulunduğu klasörü baz al — böylece hangi bilgisayarda,
# hangi konumda çalıştırılırsa çalıştırılsın (Linux/Windows/macOS fark etmez)
# doğru dosyaları bulur. Not: markdown dosyasının build_site.py ile AYNI
# klasörde olması gerekir.
script_dir = pathlib.Path(__file__).resolve().parent

md_path = script_dir / "go-ogrenme-yol-haritasi.md"
if not md_path.exists():
    raise SystemExit(
        f"Hata: {md_path} bulunamadı.\n"
        f"go-ogrenme-yol-haritasi.md dosyasının build_site.py ile aynı klasörde olduğundan emin ol."
    )
markdown = md_path.read_text(encoding="utf-8")

# Markdown'ı güvenli şekilde JS string'ine gömüyoruz
md_json = json.dumps(markdown)

html = r"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Go Öğrenme Rehberi — Sıfırdan İleri Seviyeye</title>
<meta name="description" content="Türkçe, kapsamlı Go (Golang) öğrenme rehberi. Başlangıçtan ileri seviyeye kod örnekleriyle.">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2300ACD7'/%3E%3Cpath fill='%23fff' d='M4.8,27.3c-0.1,0-0.2-0.1-0.1-0.2l0.7-0.8c0.1-0.1,0.2-0.2,0.3-0.2h11.1c0.1,0,0.2,0.1,0.1,0.2l-0.5,0.8c-0.1,0.1-0.2,0.2-0.3,0.2L4.8,27.3L4.8,27.3z M0.1,30.2C0,30.2,0,30.1,0,30l0.7-0.8C0.7,29.1,0.9,29,1,29h14.2c0.1,0,0.2,0.1,0.2,0.2l-0.2,0.7c0,0.1-0.2,0.2-0.3,0.2L0.1,30.2z M7.7,33c-0.1,0-0.2-0.1-0.1-0.2L8,32.1c0.1-0.1,0.2-0.2,0.3-0.2h6.2c0.1,0,0.2,0.1,0.2,0.2l-0.1,0.7c0,0.1-0.1,0.2-0.2,0.2L7.7,33L7.7,33z M40,26.7l-5.2,1.4c-0.5,0.1-0.5,0.2-0.9-0.3c-0.5-0.5-0.8-0.9-1.5-1.2c-2-1-3.9-0.7-5.6,0.5c-2.1,1.4-3.2,3.4-3.2,5.9c0,2.5,1.7,4.5,4.2,4.9c2.1,0.3,3.9-0.5,5.3-2.1c0.3-0.3,0.5-0.7,0.8-1.2h-6c-0.7,0-0.8-0.4-0.6-0.9c0.4-1,1.2-2.6,1.6-3.4c0.1-0.2,0.3-0.5,0.8-0.5H41c-0.1,0.8-0.1,1.7-0.2,2.5c-0.3,2.2-1.2,4.3-2.6,6.1c-2.2,3-5.2,4.8-8.9,5.3c-3.1,0.4-5.9-0.2-8.4-2.1c-2.3-1.7-3.6-4.1-4-6.9c-0.4-3.4,0.6-6.4,2.6-9.1c2.2-2.9,5.1-4.7,8.7-5.4c2.9-0.5,5.7-0.2,8.3,1.5c1.7,1.1,2.8,2.6,3.6,4.4C40.5,26.5,40.4,26.6,40,26.7L40,26.7z'/%3E%3Cpath fill='%23fff' d='M50.3,44c-2.8-0.1-5.4-0.9-7.6-2.7c-1.8-1.6-3-3.6-3.4-6c-0.6-3.5,0.4-6.6,2.5-9.4c2.3-3,5-4.5,8.7-5.2c3.2-0.6,6.2-0.2,8.9,1.6c2.5,1.7,4,4,4.4,6.9c0.5,4.2-0.7,7.6-3.6,10.6c-2.1,2.1-4.6,3.4-7.5,4C52,43.8,51.1,43.9,50.3,44L50.3,44z M57.7,31.4c0-0.4,0-0.7-0.1-1c-0.6-3.1-3.4-4.8-6.4-4.1c-2.9,0.7-4.8,2.5-5.5,5.4c-0.6,2.4,0.6,4.9,2.9,5.9c1.7,0.7,3.4,0.7,5.1-0.2C56.2,36,57.6,34,57.7,31.4L57.7,31.4z'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/atom-one-dark.min.css">
<style>
:root{
  --go-blue:#00add8;
  --go-blue-deep:#007d9c;
  --go-yellow:#fddd00;
  --go-fuchsia:#ce3262;
  --bg:#fbfcfd;
  --bg-elev:#ffffff;
  --bg-code:#0d1117;
  --sidebar-bg:#f4f7f9;
  --ink:#1a2228;
  --ink-soft:#516170;
  --ink-faint:#8a98a6;
  --border:#e2e9ee;
  --border-soft:#eef3f6;
  --accent:#007d9c;
  --accent-bg:rgba(0,173,216,0.08);
  --shadow:0 1px 3px rgba(20,40,60,0.06),0 8px 24px rgba(20,40,60,0.05);
  --maxw:780px;
}
html[data-theme="dark"]{
  --bg:#0c1116;
  --bg-elev:#141b22;
  --bg-code:#0a0e13;
  --sidebar-bg:#0f161c;
  --ink:#e4ebf1;
  --ink-soft:#9fb0bd;
  --ink-faint:#6b7c89;
  --border:#1f2a33;
  --border-soft:#18222a;
  --accent:#3dd6ff;
  --accent-bg:rgba(0,173,216,0.12);
  --shadow:0 1px 3px rgba(0,0,0,0.3),0 8px 28px rgba(0,0,0,0.35);
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{
  font-family:'Inter',system-ui,sans-serif;
  background:var(--bg);color:var(--ink);
  line-height:1.7;font-size:16.5px;
  -webkit-font-smoothing:antialiased;
}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}

/* ---- Progress bar ---- */
#progress{position:fixed;top:0;left:0;height:3px;width:0;
  background:linear-gradient(90deg,var(--go-blue),var(--go-fuchsia));
  z-index:200;transition:width .1s linear}

/* ---- Layout ---- */
.shell{display:flex;min-height:100vh}
.sidebar{
  width:300px;flex-shrink:0;background:var(--sidebar-bg);
  border-right:1px solid var(--border);
  height:100vh;position:sticky;top:0;overflow-y:auto;
  padding:0 0 40px;
}
.sidebar-head{padding:22px 24px 16px;border-bottom:1px solid var(--border)}
.logo{display:flex;align-items:center;gap:11px;font-family:'Space Grotesk',sans-serif;
  font-weight:700;font-size:19px;letter-spacing:-.02em;color:var(--ink)}
.logo .mark{width:34px;height:34px;border-radius:9px;
  background:var(--go-blue);display:grid;place-items:center;flex-shrink:0;
  box-shadow:0 2px 8px rgba(0,173,216,0.35)}
.logo .mark svg{width:22px;height:22px}
.logo .sub{display:block;font-family:'Inter',sans-serif;font-weight:500;
  font-size:11.5px;color:var(--ink-faint);letter-spacing:.04em;margin-top:2px}
.toc{padding:14px 14px 0}
.toc a{display:block;color:var(--ink-soft);font-size:13.5px;
  padding:6px 12px;border-radius:7px;line-height:1.4;
  border-left:2px solid transparent;transition:all .12s}
.toc a:hover{background:var(--accent-bg);color:var(--ink);text-decoration:none}
.toc a.lvl-1{font-weight:600;color:var(--ink);margin-top:14px;font-size:13px;
  text-transform:uppercase;letter-spacing:.03em;font-family:'Space Grotesk',sans-serif}
.toc a.lvl-1:first-child{margin-top:0}
.toc a.lvl-2{padding-left:20px}
.toc a.active{background:var(--accent-bg);color:var(--accent);
  border-left-color:var(--go-blue);font-weight:600}

/* ---- Main ---- */
.main{flex:1;min-width:0}
.topbar{position:sticky;top:0;z-index:50;display:flex;align-items:center;
  justify-content:space-between;gap:16px;padding:12px 32px;
  background:color-mix(in srgb,var(--bg) 88%,transparent);
  backdrop-filter:blur(12px);border-bottom:1px solid var(--border-soft)}
.topbar .crumb{font-size:13px;color:var(--ink-faint);font-weight:500}
.topbar .actions{display:flex;align-items:center;gap:8px}
.menu-btn{display:none}
.icon-btn{width:38px;height:38px;border-radius:9px;border:1px solid var(--border);
  background:var(--bg-elev);color:var(--ink-soft);cursor:pointer;
  display:grid;place-items:center;transition:all .15s;font-size:17px}
.icon-btn:hover{color:var(--accent);border-color:var(--go-blue)}

.content{max-width:var(--maxw);margin:0 auto;padding:40px 32px 120px}

/* ---- Hero ---- */
.hero{margin-bottom:48px;padding-bottom:36px;border-bottom:1px solid var(--border)}
.hero .eyebrow{font-family:'JetBrains Mono',monospace;font-size:12.5px;
  color:var(--go-blue-deep);font-weight:500;letter-spacing:.08em;
  text-transform:uppercase;margin-bottom:16px}
html[data-theme="dark"] .hero .eyebrow{color:var(--accent)}
.hero h1{font-family:'Space Grotesk',sans-serif;font-weight:700;
  font-size:clamp(34px,5vw,52px);line-height:1.05;letter-spacing:-.03em;
  margin-bottom:18px}
.hero h1 .accent{color:var(--go-blue)}
.hero p.lead{font-size:18px;color:var(--ink-soft);max-width:620px}
.hero .badges{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.hero .badge{display:inline-flex;align-items:center;gap:7px;
  padding:7px 14px;border-radius:999px;font-size:13px;font-weight:600;
  border:1px solid var(--border);background:var(--bg-elev)}
.hero .badge .dot{width:9px;height:9px;border-radius:50%}

/* ---- Typography in content ---- */
.content h1{font-family:'Space Grotesk',sans-serif;font-weight:700;
  font-size:30px;letter-spacing:-.02em;margin:64px 0 8px;padding-top:20px;
  scroll-margin-top:80px;line-height:1.15}
.content h1:first-of-type{margin-top:0}
.content h2{font-family:'Space Grotesk',sans-serif;font-weight:600;
  font-size:23px;letter-spacing:-.01em;margin:44px 0 14px;
  scroll-margin-top:80px;padding-top:8px}
.content h3{font-family:'Space Grotesk',sans-serif;font-weight:600;
  font-size:18px;margin:30px 0 10px;scroll-margin-top:80px}
.content h1+p,.content h2+p,.content h3+p{margin-top:0}
.content p{margin:14px 0}
.content ul,.content ol{margin:14px 0;padding-left:26px}
.content li{margin:6px 0}
.content strong{font-weight:600;color:var(--ink)}

/* level section anchors get colored left accent */
.content h1[id^="🟢"],.content h1[id*="başlangıç"]{}

/* ---- Inline code ---- */
.content :not(pre)>code{font-family:'JetBrains Mono',monospace;font-size:.86em;
  background:var(--accent-bg);color:var(--go-blue-deep);
  padding:2px 6px;border-radius:5px;font-weight:500;
  border:1px solid color-mix(in srgb,var(--go-blue) 18%,transparent)}
html[data-theme="dark"] .content :not(pre)>code{color:var(--accent)}

/* ---- Code blocks ---- */
.content pre{background:var(--bg-code);border-radius:12px;
  margin:18px 0;overflow:hidden;border:1px solid var(--border);
  box-shadow:var(--shadow);position:relative}
.code-wrap{position:relative}
.code-lang{position:absolute;top:0;right:0;font-family:'JetBrains Mono',monospace;
  font-size:10.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
  color:#5a6b78;padding:8px 14px;z-index:2;pointer-events:none}
.content pre code{display:block;font-family:'JetBrains Mono',monospace;
  font-size:13.5px;line-height:1.65;padding:18px 20px;overflow-x:auto;
  background:transparent;color:#c9d1d9;border:none}
.copy-btn{position:absolute;top:7px;right:8px;z-index:3;
  background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);
  color:#9aa7b2;font-size:11px;font-family:'Inter',sans-serif;font-weight:500;
  padding:5px 10px;border-radius:6px;cursor:pointer;opacity:0;transition:all .15s}
.content pre:hover .copy-btn{opacity:1}
.copy-btn:hover{background:var(--go-blue);color:#fff;border-color:var(--go-blue)}
.code-lang.hide{display:none}

/* ---- Blockquotes / callouts ---- */
.content blockquote{margin:18px 0;padding:14px 18px;border-radius:0 10px 10px 0;
  background:var(--accent-bg);border-left:3px solid var(--go-blue);
  color:var(--ink-soft)}
.content blockquote p{margin:4px 0}
.content blockquote strong{color:var(--ink)}

/* ---- Tables ---- */
.content table{width:100%;border-collapse:collapse;margin:20px 0;font-size:14.5px;
  border:1px solid var(--border);border-radius:10px;overflow:hidden;
  box-shadow:var(--shadow)}
.content thead{background:var(--accent-bg)}
.content th{text-align:left;font-weight:600;padding:11px 15px;
  font-family:'Space Grotesk',sans-serif;color:var(--ink);
  border-bottom:1px solid var(--border)}
.content td{padding:10px 15px;border-bottom:1px solid var(--border-soft);
  color:var(--ink-soft);vertical-align:top}
.content tbody tr:last-child td{border-bottom:none}
.content tbody tr:hover{background:var(--accent-bg)}
.content td code{white-space:nowrap}

/* ---- HR ---- */
.content hr{border:none;height:1px;background:var(--border);margin:48px 0}

/* ---- Footer ---- */
.foot{margin-top:80px;padding-top:30px;border-top:1px solid var(--border);
  font-size:13.5px;color:var(--ink-faint);text-align:center}
.foot a{font-weight:500}

/* ---- Scrollbar ---- */
.sidebar::-webkit-scrollbar,.content pre code::-webkit-scrollbar{width:8px;height:8px}
.sidebar::-webkit-scrollbar-thumb{background:var(--border);border-radius:8px}
.content pre code::-webkit-scrollbar-thumb{background:#30363d;border-radius:8px}

/* ---- Mobile ---- */
.backdrop{display:none}
@media(max-width:980px){
  .sidebar{position:fixed;left:0;top:0;z-index:120;transform:translateX(-100%);
    transition:transform .25s ease;box-shadow:var(--shadow)}
  .sidebar.open{transform:translateX(0)}
  .menu-btn{display:grid}
  .backdrop.show{display:block;position:fixed;inset:0;background:rgba(0,0,0,0.4);z-index:110}
  .content{padding:28px 20px 100px}
  .topbar{padding:10px 18px}
}
</style>
</head>
<body>
<div id="progress"></div>
<div class="shell">
  <aside class="sidebar" id="sidebar">
    <div class="sidebar-head">
      <div class="logo">
        <span class="mark">
          <svg viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path fill="#fff" d="M4.8,27.3c-0.1,0-0.2-0.1-0.1-0.2l0.7-0.8c0.1-0.1,0.2-0.2,0.3-0.2h11.1c0.1,0,0.2,0.1,0.1,0.2l-0.5,0.8c-0.1,0.1-0.2,0.2-0.3,0.2L4.8,27.3L4.8,27.3z M0.1,30.2C0,30.2,0,30.1,0,30l0.7-0.8C0.7,29.1,0.9,29,1,29h14.2c0.1,0,0.2,0.1,0.2,0.2l-0.2,0.7c0,0.1-0.2,0.2-0.3,0.2L0.1,30.2z M7.7,33c-0.1,0-0.2-0.1-0.1-0.2L8,32.1c0.1-0.1,0.2-0.2,0.3-0.2h6.2c0.1,0,0.2,0.1,0.2,0.2l-0.1,0.7c0,0.1-0.1,0.2-0.2,0.2L7.7,33L7.7,33z M40,26.7l-5.2,1.4c-0.5,0.1-0.5,0.2-0.9-0.3c-0.5-0.5-0.8-0.9-1.5-1.2c-2-1-3.9-0.7-5.6,0.5c-2.1,1.4-3.2,3.4-3.2,5.9c0,2.5,1.7,4.5,4.2,4.9c2.1,0.3,3.9-0.5,5.3-2.1c0.3-0.3,0.5-0.7,0.8-1.2h-6c-0.7,0-0.8-0.4-0.6-0.9c0.4-1,1.2-2.6,1.6-3.4c0.1-0.2,0.3-0.5,0.8-0.5H41c-0.1,0.8-0.1,1.7-0.2,2.5c-0.3,2.2-1.2,4.3-2.6,6.1c-2.2,3-5.2,4.8-8.9,5.3c-3.1,0.4-5.9-0.2-8.4-2.1c-2.3-1.7-3.6-4.1-4-6.9c-0.4-3.4,0.6-6.4,2.6-9.1c2.2-2.9,5.1-4.7,8.7-5.4c2.9-0.5,5.7-0.2,8.3,1.5c1.7,1.1,2.8,2.6,3.6,4.4C40.5,26.5,40.4,26.6,40,26.7L40,26.7z"/>
            <path fill="#fff" d="M50.3,44c-2.8-0.1-5.4-0.9-7.6-2.7c-1.8-1.6-3-3.6-3.4-6c-0.6-3.5,0.4-6.6,2.5-9.4c2.3-3,5-4.5,8.7-5.2c3.2-0.6,6.2-0.2,8.9,1.6c2.5,1.7,4,4,4.4,6.9c0.5,4.2-0.7,7.6-3.6,10.6c-2.1,2.1-4.6,3.4-7.5,4C52,43.8,51.1,43.9,50.3,44L50.3,44z M57.7,31.4c0-0.4,0-0.7-0.1-1c-0.6-3.1-3.4-4.8-6.4-4.1c-2.9,0.7-4.8,2.5-5.5,5.4c-0.6,2.4,0.6,4.9,2.9,5.9c1.7,0.7,3.4,0.7,5.1-0.2C56.2,36,57.6,34,57.7,31.4L57.7,31.4z"/>
          </svg>
        </span>
        <span>Go Rehberi
          <span class="sub">Sıfırdan ileri seviyeye</span>
        </span>
      </div>
    </div>
    <nav class="toc" id="toc"></nav>
  </aside>
  <div class="backdrop" id="backdrop"></div>

  <main class="main">
    <div class="topbar">
      <button class="icon-btn menu-btn" id="menuBtn" aria-label="Menü">☰</button>
      <span class="crumb" id="crumb">Go Öğrenme Rehberi</span>
      <div class="actions">
        <button class="icon-btn" id="themeBtn" aria-label="Tema değiştir">◐</button>
      </div>
    </div>
    <div class="content">
      <div class="hero">
        <div class="eyebrow">// golang • türkçe • güncel: go 1.26</div>
        <h1>Sıfırdan İleri Seviyeye <span class="accent">Go</span> Öğrenme Rehberi</h1>
        <p class="lead">Değişkenlerden eşzamanlılığa, standart kütüphaneden proje mimarisine kadar Go'yu adım adım, kod örnekleriyle öğren. Resmi Go dökümantasyonundan derlendi.</p>
        <div class="badges">
          <span class="badge"><span class="dot" style="background:#63c132"></span>Başlangıç</span>
          <span class="badge"><span class="dot" style="background:#f5a623"></span>Orta</span>
          <span class="badge"><span class="dot" style="background:#e0464b"></span>İleri</span>
        </div>
      </div>
      <div id="doc"></div>
      <div class="foot">
        <p>Bu rehber resmi <a href="https://go.dev/doc/">go.dev/doc</a> kaynaklarından derlenmiştir · Go ve Gopher logosu Google'a aittir.</p>
      </div>
    </div>
  </main>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/marked/12.0.0/marked.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/languages/go.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/languages/bash.min.js"></script>
<script>
const MD = __MARKDOWN__;

// slug üretici
function slugify(t){return t.toLowerCase().trim()
  .replace(/[🟢🟡🔴📦🔧🏗️⚠️💡🧰📌]/gu,'')
  .replace(/[^\w\sçğıöşüа-я-]/g,'').replace(/\s+/g,'-').replace(/-+/g,'-')
  .replace(/^-|-$/g,'');}

// İçindekiler ile başlığı atlayıp gövdeyi al (ilk "---" sonrası)
let body = MD;
const tocMarker = body.indexOf('## İçindekiler');
if(tocMarker>-1){
  const after = body.indexOf('---', body.indexOf('---',tocMarker)+3);
}
// "Go Nedir" başlığından itibaren render et (kendi hero'muz var)
const startIdx = body.indexOf('## Go Nedir');
if(startIdx>-1){ body = body.slice(startIdx); }

const renderer = new marked.Renderer();
const headings = [];

marked.setOptions({ breaks:false, gfm:true });

// Render
let html = marked.parse(body);

document.getElementById('doc').innerHTML = html;

// Başlıklara id ata (marked id eklemediyse)
document.querySelectorAll('#doc h1,#doc h2,#doc h3').forEach(h=>{
  if(!h.id) h.id=slugify(h.textContent);
});

// highlight uygula
document.querySelectorAll('#doc pre code').forEach(block=>{
  if(!block.classList.contains('hljs')){
    try{hljs.highlightElement(block);}catch(e){}
  }
  // dil etiketi + kopyala
  const pre=block.parentElement;
  const cls=[...block.classList].find(c=>c.startsWith('language-'));
  let lang=cls?cls.replace('language-',''):'';
  if(lang==='text'||lang==='')lang='';
  const wrap=document.createElement('div');wrap.className='code-wrap';
  pre.parentNode.insertBefore(wrap,pre);wrap.appendChild(pre);
  if(lang){const tag=document.createElement('span');tag.className='code-lang';
    tag.textContent=lang;wrap.appendChild(tag);}
  const btn=document.createElement('button');btn.className='copy-btn';btn.textContent='kopyala';
  btn.onclick=()=>{navigator.clipboard.writeText(block.textContent);
    btn.textContent='kopyalandı ✓';setTimeout(()=>btn.textContent='kopyala',1500);};
  wrap.appendChild(btn);
});

// İçindekiler (sadece h1 ve h2)
const toc=document.getElementById('toc');
const navItems=[];
document.querySelectorAll('#doc h1,#doc h2').forEach(h=>{
  const a=document.createElement('a');
  a.href='#'+h.id;a.textContent=h.textContent;
  a.className=h.tagName==='H1'?'lvl-1':'lvl-2';
  a.onclick=()=>{closeSidebar();};
  toc.appendChild(a);
  navItems.push({a,h});
});

// Scroll spy + progress
const crumb=document.getElementById('crumb');
function onScroll(){
  const sc=window.scrollY;
  const docH=document.documentElement.scrollHeight-window.innerHeight;
  document.getElementById('progress').style.width=(sc/docH*100)+'%';
  let cur=navItems[0];
  for(const it of navItems){
    if(it.h.getBoundingClientRect().top<=120) cur=it; else break;
  }
  navItems.forEach(it=>it.a.classList.toggle('active',it===cur));
  if(cur){crumb.textContent=cur.h.textContent;
    const act=document.querySelector('.toc a.active');
    if(act&&!isInView(act))act.scrollIntoView({block:'nearest'});}
}
function isInView(el){const r=el.getBoundingClientRect();
  const s=document.getElementById('sidebar').getBoundingClientRect();
  return r.top>=s.top&&r.bottom<=s.bottom;}
window.addEventListener('scroll',onScroll,{passive:true});
onScroll();

// Tema
const root=document.documentElement;
const saved=localStorage.getItem('go-theme');
if(saved)root.setAttribute('data-theme',saved);
else if(matchMedia('(prefers-color-scheme:dark)').matches)root.setAttribute('data-theme','dark');
document.getElementById('themeBtn').onclick=()=>{
  const next=root.getAttribute('data-theme')==='dark'?'light':'dark';
  root.setAttribute('data-theme',next);localStorage.setItem('go-theme',next);
};

// Mobil menü
const sidebar=document.getElementById('sidebar');
const backdrop=document.getElementById('backdrop');
function closeSidebar(){sidebar.classList.remove('open');backdrop.classList.remove('show');}
document.getElementById('menuBtn').onclick=()=>{
  sidebar.classList.add('open');backdrop.classList.add('show');};
backdrop.onclick=closeSidebar;
</script>
</body>
</html>
"""

html = html.replace("__MARKDOWN__", md_json)
out = script_dir / "index.html"
out.write_text(html, encoding="utf-8")
print(f"index.html oluşturuldu: {len(html)} karakter")
print(f"Konum: {out}")
