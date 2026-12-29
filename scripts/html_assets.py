# -*- coding: utf-8 -*-
"""HTML 版样式、交互脚本与页面骨架（供 build_html.py 引用）。"""

CSS = r'''
:root{
  --topbar-h: 56px; --sidebar-w: 304px;
  --bg:#f5f7fa; --panel:#ffffff; --ink:#1c2733; --muted:#5d6b7a;
  --line:#dbe3ec; --accent:#1f4e79; --accent-soft:#e8f1fa;
  --warm:#b45309; --warm-bg:#fff8ec; --warm-line:#eed8ad; --red:#b42318;
  --font-ui:"Segoe UI","Microsoft YaHei","PingFang SC","Noto Sans SC",Arial,sans-serif;
  --font-body:"Source Han Serif SC","Songti SC","SimSun","Noto Serif SC",Georgia,serif;
  --font-hei:"Microsoft YaHei","PingFang SC","Noto Sans SC","SimHei",sans-serif;
  --font-math:"Cambria Math","Latin Modern Math","STIX Two Math","Times New Roman",serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;font-size:16px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--font-body);line-height:1.9;font-size:1rem;overflow-x:clip}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
#progress{position:fixed;left:0;top:0;height:3px;width:100%;z-index:60;background:transparent;pointer-events:none}
#progressBar{display:block;height:100%;width:0;background:linear-gradient(90deg,#1f4e79,#3d8bfd)}
.topbar{position:sticky;top:0;z-index:50;height:var(--topbar-h);display:flex;align-items:center;gap:12px;padding:0 max(16px,env(safe-area-inset-right)) 0 max(16px,env(safe-area-inset-left));background:rgba(255,255,255,.96);backdrop-filter:saturate(150%) blur(6px);border-bottom:1px solid var(--line);font-family:var(--font-ui)}
.brand{font-family:var(--font-hei);font-weight:700;color:var(--accent);font-size:1.02rem;white-space:nowrap;min-width:0;overflow:hidden;text-overflow:ellipsis}
.ch-jump{display:flex;gap:4px;margin-left:4px;flex-shrink:0}
.ch-jump a{padding:4px 10px;border-radius:999px;color:var(--ink);font-size:.86rem;white-space:nowrap}
.ch-jump a:hover{background:var(--accent-soft);text-decoration:none}
.searchbox{position:relative;flex:1;min-width:140px;max-width:430px;margin-left:auto}
#searchInput{width:100%;padding:7px 12px;border:1px solid #c8d5e3;border-radius:999px;font:inherit;font-size:.88rem;outline:none;background:#fbfdff}
#searchInput:focus{border-color:#5a91c8;box-shadow:0 0 0 3px rgba(61,140,244,.15);background:#fff}
.search-results{position:absolute;top:calc(100% + 6px);left:0;right:0;max-height:60vh;overflow:auto;background:#fff;border:1px solid var(--line);border-radius:10px;box-shadow:0 10px 30px rgba(20,40,70,.16);padding:4px;z-index:70;font-family:var(--font-ui);font-size:.86rem;line-height:1.5}
.sr-item{display:block;padding:6px 9px;border-radius:7px;color:var(--ink)}
.sr-item:hover,.sr-item.selected{background:var(--accent-soft);text-decoration:none}
.sr-kind{display:inline-block;min-width:3.2em;font-size:.74rem;color:#fff;background:#7a8da3;border-radius:5px;padding:0 5px;margin-right:6px;text-align:center;vertical-align:1px}
.sr-kind.k-知识点{background:#1f4e79}.sr-kind.k-例题{background:#2563a8}.sr-kind.k-习题{background:#0f766e}
.sr-d{color:var(--muted);margin-left:6px;font-size:.8rem}
.sr-empty{padding:10px 12px;color:var(--muted)}
.tools{display:flex;gap:6px;flex-shrink:0}
.tool-btn,.icon-btn{border:1px solid #c8d5e3;background:#fff;color:var(--ink);border-radius:8px;padding:5px 10px;font:inherit;font-size:.82rem;cursor:pointer;font-family:var(--font-ui);white-space:nowrap}
.tool-btn:hover,.icon-btn:hover{background:var(--accent-soft);border-color:#9dbbd8}
.icon-btn{display:none;font-size:1.05rem;padding:4px 9px}
.layout{display:flex;min-height:calc(100vh - var(--topbar-h))}
.sidebar{position:fixed;top:var(--topbar-h);bottom:0;left:0;width:var(--sidebar-w);background:#fff;border-right:1px solid var(--line);z-index:40;display:flex;flex-direction:column;font-family:var(--font-ui)}
.sidebar-head{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:10px 12px 10px 16px;font-weight:700;color:var(--accent);border-bottom:1px solid var(--line);font-size:.9rem;letter-spacing:.06em;font-family:var(--font-hei)}
.side-close{display:none;align-items:center;justify-content:center;width:30px;height:30px;border-radius:8px;border:1px solid var(--line);background:#fff;color:var(--ink);font-size:.95rem;cursor:pointer;line-height:1}
.side-tools{display:flex;gap:6px;padding:8px 10px;border-bottom:1px solid var(--line);font-family:var(--font-ui)}
.side-btn{flex:1;border:1px solid #c8d5e3;background:#f7fafc;color:var(--accent);border-radius:8px;padding:6px 6px;font:inherit;font-size:.8rem;cursor:pointer;font-family:var(--font-ui);white-space:nowrap}
.side-btn:hover{background:var(--accent-soft);border-color:#9dbbd8}
.side-scroll{overflow-y:auto;flex:1 1 auto;-webkit-overflow-scrolling:touch;padding:8px 8px calc(28px + env(safe-area-inset-bottom))}
.side-group{margin-bottom:10px}
.side-ch{display:block;padding:7px 10px;border-radius:8px;font-weight:700;color:var(--accent);font-size:.93rem}
.side-ch:hover{background:var(--accent-soft);text-decoration:none}
.side-group ul{list-style:none;margin:2px 0 0;padding:0 0 0 6px}
.side-kp{display:block;padding:4px 10px;margin:1px 0;border-left:3px solid transparent;border-radius:0 7px 7px 0;color:#33475b;font-size:.83rem;line-height:1.45}
.side-kp:hover{background:#f1f6fb;text-decoration:none}
.side-kp.active{background:var(--accent-soft);border-left-color:var(--accent);color:var(--accent);font-weight:600}
.side-quick{border-top:1px dashed var(--line);margin-top:10px;padding-top:10px}
.side-quick a{display:block;padding:5px 10px;font-size:.86rem;border-radius:7px}
.side-quick a:hover{background:var(--accent-soft);text-decoration:none}
.overlay{position:fixed;inset:0;background:rgba(15,25,40,.35);z-index:35;display:none}
.content{margin-left:var(--sidebar-w);flex:1;min-width:0;padding:22px 30px 80px;max-width:1080px}
.hero{background:linear-gradient(135deg,#123a5e 0%,#1f4e79 55%,#2f6da3 100%);color:#fff;border-radius:18px;padding:30px 32px 24px;box-shadow:0 10px 26px rgba(18,58,94,.22)}
.hero-kicker{display:inline-block;font-family:var(--font-ui);font-size:.8rem;letter-spacing:.12em;opacity:.85;border:1px solid rgba(255,255,255,.4);border-radius:999px;padding:2px 12px}
.hero h1{font-family:var(--font-hei);font-size:2.15rem;line-height:1.3;margin:14px 0 8px;font-weight:800;letter-spacing:.02em}
.hero-sub{font-family:var(--font-ui);font-size:.95rem;opacity:.92;margin:0 0 14px}
.hero-stats{display:flex;flex-wrap:wrap;gap:10px;margin:6px 0 16px}
.stat{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.22);border-radius:10px;padding:6px 14px;font-family:var(--font-ui);display:flex;align-items:baseline;gap:6px;font-size:.84rem}
.stat b{font-size:1.25rem}
.hero-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:6px 0 14px}
.hcard{display:flex;flex-direction:column;gap:2px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:12px;padding:10px 14px;color:#fff}
.hcard:hover{background:rgba(255,255,255,.2);text-decoration:none}
.hc-num{font-family:var(--font-ui);font-size:.78rem;opacity:.85;letter-spacing:.08em}
.hc-name{font-family:var(--font-hei);font-size:1.15rem;font-weight:700}
.hc-meta{font-family:var(--font-ui);font-size:.76rem;opacity:.85}
.hero-tips{font-family:var(--font-ui);font-size:.83rem;line-height:1.75;background:rgba(0,0,0,.18);border-radius:10px;padding:10px 14px;opacity:.95}
.hero-tips b{color:#ffe9b3}
.index-section{margin-top:26px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 22px 22px}
.index-section>h2{font-family:var(--font-hei);font-size:1.4rem;margin:2px 0 10px;color:var(--accent)}
.idx-tabs{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px;font-family:var(--font-ui)}
.idx-tab{border:1px solid var(--line);background:#f7fafc;border-radius:999px;padding:5px 16px;font:inherit;font-size:.86rem;cursor:pointer;color:var(--ink)}
.idx-tab:hover{background:var(--accent-soft)}
.idx-tab.active{background:var(--accent);border-color:var(--accent);color:#fff}
.idx-panel{display:none}
.idx-panel.active{display:block}
.idx-block{margin-bottom:14px}
.idx-block h3{font-family:var(--font-hei);font-size:1.02rem;margin:12px 0 6px;color:var(--accent)}
.idx-kp-list{margin:4px 0 2px;padding-left:1.4em;font-size:.95rem;line-height:1.8}
.idx-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:6px;font-family:var(--font-ui);font-size:.85rem}
.idx-item{display:flex;gap:8px;align-items:baseline;border:1px solid var(--line);border-radius:8px;padding:5px 10px;background:#fbfdff;line-height:1.45;min-width:0}
.idx-item:hover{background:var(--accent-soft);text-decoration:none;border-color:#b9d2ea}
.idx-item b{white-space:nowrap;color:var(--accent)}
.idx-snip{color:var(--muted);font-size:.78rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}
.idx-item.hw{border-color:#f0c2bd;background:#fff7f6}
.idx-item.hw b{color:var(--red)}
.mini-hw{font-size:.68rem;color:#fff;background:var(--red);border-radius:4px;padding:0 4px;margin-left:4px;vertical-align:1px}
.chapter{margin-top:34px;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:24px 28px 28px;box-shadow:0 2px 10px rgba(20,40,70,.04)}
.chapter-head{border-bottom:2px solid var(--accent);padding-bottom:12px;margin-bottom:6px}
.ch-eyebrow{font-family:var(--font-ui);font-size:.74rem;letter-spacing:.18em;color:var(--muted)}
.chapter-head h1{font-family:var(--font-hei);font-size:1.8rem;margin:4px 0 4px;color:var(--accent)}
.ch-meta{font-family:var(--font-ui);font-size:.85rem;color:var(--muted);margin:2px 0 10px}
.kp-chips{display:flex;flex-wrap:wrap;gap:6px}
.kp-chips a{font-family:var(--font-ui);font-size:.78rem;padding:2px 10px;border-radius:999px;background:var(--accent-soft);color:var(--accent)}
.kp-chips a:hover{background:#d6e6f7;text-decoration:none}
.kp{padding-top:20px;margin-top:22px;border-top:1px solid var(--line);scroll-margin-top:calc(var(--topbar-h) + 12px)}
.kp>h2{font-family:var(--font-hei);font-size:1.32rem;line-height:1.5;margin:0 0 10px;color:#16324d;display:flex;flex-wrap:wrap;align-items:baseline;gap:8px;scroll-margin-top:calc(var(--topbar-h) + 12px)}
.kpnum{display:inline-block;background:var(--accent);color:#fff;font-size:.8rem;border-radius:7px;padding:1px 9px;font-weight:600;white-space:nowrap;vertical-align:2px}
.kptitle{font-weight:700}
.chapter,.kp h2,.problem{scroll-margin-top:calc(var(--topbar-h) + 12px)}
.keypoints{background:linear-gradient(180deg,#f4f9ff,#edf5fc);border:1px solid #cee0f2;border-left:4px solid var(--accent);border-radius:10px;padding:10px 18px 6px;margin:10px 0 14px}
.box-head{font-family:var(--font-hei);font-weight:700;color:var(--accent);font-size:.95rem;letter-spacing:.06em;margin-bottom:2px}
.keypoints ul{margin:4px 0 8px;padding-left:1.35em}
.keypoints li{margin:4px 0}
.explain{display:grid;grid-template-columns:1fr;gap:10px;margin:12px 0 16px}
.exp-card{border-radius:12px;padding:12px 18px 10px;border:1px solid var(--line)}
.exp-plain{background:var(--warm-bg);border-color:var(--warm-line);border-left:4px solid #d99a2b}
.exp-detail{background:#fff;border-color:#d5e1ee;border-left:4px solid #2f6da3}
.exp-head{font-family:var(--font-hei);font-weight:700;font-size:.95rem;letter-spacing:.06em;margin-bottom:2px}
.exp-plain .exp-head{color:var(--warm)}
.exp-detail .exp-head{color:var(--accent)}
.exp-body p{margin:6px 0}
.exp-body ul,.exp-body ol{margin:4px 0;padding-left:1.4em}
.group-title{font-family:var(--font-hei);font-size:1.08rem;color:var(--accent);margin:20px 0 8px;padding-left:10px;border-left:4px solid var(--accent);line-height:1.4}
.problem{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 18px 12px;margin:12px 0;box-shadow:0 1px 3px rgba(20,40,70,.04)}
.problem.hw{border-color:#f2c7c2;box-shadow:0 1px 4px rgba(180,35,24,.08)}
.problem .prob-head{margin:0;font-weight:600}
.problem p{margin:6px 0}
.problem>p:first-child{margin-top:0}
.ptag{display:inline-block;font-family:var(--font-ui);font-size:.82rem;font-weight:700;border-radius:7px;padding:1px 9px;margin-right:8px;color:#fff;vertical-align:1px;white-space:nowrap}
.example .ptag{background:#2f6da3}
.exercise .ptag{background:#0f766e}
.hwtag{color:var(--red);font-weight:700;font-size:.9rem}
details.solution{margin-top:10px;border-top:1px dashed #cbd8e5;padding-top:8px}
details.solution>summary{cursor:pointer;list-style:none;display:inline-flex;align-items:center;gap:6px;color:var(--accent);font-family:var(--font-ui);font-weight:600;font-size:.86rem;padding:3px 12px;border:1px solid #c3d7ea;border-radius:999px;background:#f2f7fc;user-select:none}
details.solution>summary::-webkit-details-marker{display:none}
details.solution>summary:hover{background:#e4eef9}
details.solution .chev::before{content:"▸";display:inline-block;transition:transform .15s}
details.solution[open] .chev::before{transform:rotate(90deg)}
.sc-open{display:none}
details.solution[open] .sc-open{display:inline}
details.solution[open] .sc-close{display:none}
.sol-body{margin-top:10px;padding:10px 16px 8px;background:#f7fafc;border-left:3px solid #9fbfdf;border-radius:0 10px 10px 0}
.sol-body>p:first-child{margin-top:0}
.sol-label{color:var(--accent);font-weight:800;margin-right:6px}
.figcaption{font-family:var(--font-ui);font-size:.82rem;color:var(--muted);text-align:center;margin:2px 0 10px;line-height:1.5}
img.fig-img{display:block;max-width:100%;height:auto;margin:10px auto 4px;border-radius:4px}
p,li,dd{overflow-wrap:break-word}
.chapter,.kp,.problem,.exp-card,.keypoints,.idx-panel,.exp-body,.sol-body{min-width:0}
table{border-collapse:collapse;margin:10px auto;font-size:.92rem;max-width:100%}
th,td{border:1px solid #c3d0de;padding:4px 12px;text-align:center}
th{background:#eef4fa;font-family:var(--font-hei)}
math{font-family:var(--font-math);font-size:1.03em}
math[display="block"]{display:block;max-width:100%;overflow-x:auto;overflow-y:hidden;margin:.55em auto;padding:2px 0}
annotation{display:none}
.katex{font-size:1.05em;color:inherit}
.katex-display{display:block;max-width:100%;overflow-x:auto;overflow-y:hidden;margin:.65em 0;padding:2px 0}
.katex-display>.katex{white-space:nowrap}
code,pre{font-family:Consolas,"Courier New",monospace;font-size:.9em}
pre{background:#f3f6f9;padding:8px 12px;border-radius:8px;overflow:auto}
blockquote{margin:8px 0;padding:4px 14px;border-left:3px solid #c3d0de;color:#42546a}
#toTop{position:fixed;right:22px;bottom:24px;z-index:45;width:42px;height:42px;border-radius:50%;border:1px solid #b9cde0;background:#fff;color:var(--accent);font-size:1.15rem;cursor:pointer;box-shadow:0 4px 14px rgba(20,40,70,.18);opacity:0;pointer-events:none;transition:opacity .2s}
#toTop.show{opacity:1;pointer-events:auto}
.toast{position:fixed;left:50%;bottom:30px;transform:translateX(-50%);background:rgba(20,35,55,.9);color:#fff;padding:7px 18px;border-radius:999px;font-family:var(--font-ui);font-size:.84rem;opacity:0;pointer-events:none;transition:opacity .25s;z-index:80}
.toast.show{opacity:1}
@media (max-width:1200px){:root{--sidebar-w:264px}}
@media (max-width:1180px){.ch-jump{display:none}}
@media (max-width:980px){
  .icon-btn{display:inline-flex;align-items:center;justify-content:center}
  .sidebar{top:var(--topbar-h);width:min(86vw,320px);transform:translateX(-105%);transition:transform .2s ease;box-shadow:8px 0 30px rgba(15,25,40,.18);padding-bottom:env(safe-area-inset-bottom)}
  body.nav-open .sidebar{transform:translateX(0)}
  body.nav-open .overlay{display:block}
  .side-close{display:inline-flex}
  .tools #expandAll,.tools #collapseAll{display:none}
  .content{margin-left:0;padding:16px 14px 70px}
  .brand{font-size:.94rem}
  .tools .tool-btn{padding:4px 7px;font-size:.76rem}
  .hero{padding:20px 18px 16px}
  .hero h1{font-size:1.6rem}
  .hero-cards{grid-template-columns:1fr}
  .chapter{padding:16px 15px 20px}
  .side-kp{padding:8px 10px;font-size:.9rem}
  .side-ch{padding:9px 10px}
  details.solution>summary{padding:7px 14px;font-size:.88rem}
  .kp-chips a{padding:4px 11px}
  .idx-tab{padding:7px 14px}
}
@media (max-width:720px){
  :root{--topbar-h:98px}
  .topbar{display:grid;grid-template-columns:auto 1fr auto;grid-template-rows:38px 40px;row-gap:4px;column-gap:8px;height:auto;min-height:0;padding:6px max(10px,env(safe-area-inset-right)) 6px max(10px,env(safe-area-inset-left));align-items:center}
  .icon-btn{grid-column:1;grid-row:1;display:inline-flex;align-items:center;justify-content:center;width:38px;height:36px;padding:0;font-size:1.1rem}
  .brand{grid-column:2;grid-row:1;font-size:1rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}
  .tools{grid-column:3;grid-row:1;gap:5px}
  .tools #expandAll,.tools #collapseAll{display:none}
  .tools .tool-btn{padding:5px 8px;font-size:.8rem}
  .tools .icon-btn{padding:4px 8px}
  .searchbox{grid-column:1/-1;grid-row:2;max-width:none;width:100%;min-width:0;margin-left:0}
  #searchInput{padding:8px 14px;font-size:.9rem}
  .sidebar{top:var(--topbar-h)}
  .sidebar-head{padding:12px 12px 12px 16px;font-size:.95rem}
  .side-kp{padding:10px 10px;font-size:.94rem;line-height:1.5}
  .side-ch{padding:10px;font-size:.98rem}
  .search-results{max-height:55vh}
}
@media (max-width:640px){
  .content{padding:12px 10px 64px}
  .hero{padding:18px 14px 14px;border-radius:14px}
  .hero h1{font-size:1.42rem}
  .hero-kicker{font-size:.72rem;padding:2px 10px}
  .hero-sub{font-size:.82rem;margin-bottom:10px}
  .hero-stats{gap:6px}
  .hero-stats .stat{padding:4px 9px;font-size:.76rem}
  .stat b{font-size:1.05rem}
  .hero-cards{gap:8px}
  .hcard{padding:8px 11px}
  .hero-tips{padding:9px 11px;font-size:.78rem}
  .index-section{padding:14px 12px 16px;border-radius:12px}
  .index-section>h2{font-size:1.18rem}
  .idx-tab{padding:6px 12px;font-size:.8rem}
  .idx-grid{grid-template-columns:1fr}
  .idx-item{padding:8px 10px}
  .chapter{padding:14px 12px 18px;border-radius:12px}
  .chapter-head h1{font-size:1.42rem}
  .ch-meta{font-size:.78rem}
  .kp{padding-top:16px;margin-top:18px}
  .kp>h2{font-size:1.06rem;line-height:1.55;gap:6px}
  .kpnum{font-size:.72rem;padding:1px 7px}
  .keypoints{padding:9px 12px 4px}
  .keypoints ul{padding-left:1.15em}
  .exp-card{padding:10px 12px 8px}
  .exp-head{font-size:.88rem}
  .group-title{font-size:.98rem;margin:16px 0 6px}
  .problem{padding:10px 12px;border-radius:10px}
  .ptag{font-size:.74rem;padding:1px 7px;margin-right:6px}
  .sol-body{padding:9px 11px 6px}
  .figcaption{font-size:.76rem}
  details.solution>summary{padding:8px 15px;font-size:.86rem}
  #toTop{right:12px;bottom:14px;width:38px;height:38px}
  .toast{bottom:16px;font-size:.78rem;max-width:92vw;text-align:center}
  .side-tools{padding:8px}
  .side-btn{padding:8px 6px;font-size:.82rem}
}
@media print{
  .topbar,.sidebar,.overlay,#toTop,.toast,#progress,.idx-tabs,.kp-chips,.chapter-head .ch-meta{display:none!important}
  body{background:#fff}
  .content{margin:0;padding:0;max-width:none}
  .hero{background:#fff;color:#000;box-shadow:none;border:1px solid #999}
  .chapter{border:none;box-shadow:none;padding:0;margin-top:16px;page-break-before:always}
  .chapter:first-of-type{page-break-before:auto}
  .problem{break-inside:avoid;box-shadow:none}
  .idx-panel{display:block!important}
}
'''

JS = r'''
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var toastTimer = null;
  function toast(msg) {
    var t = $('#toast'); t.textContent = msg; t.classList.add('show');
    clearTimeout(toastTimer); toastTimer = setTimeout(function () { t.classList.remove('show'); }, 1800);
  }

  function setAllSolutions(open) {
    $$('details.solution').forEach(function (d) { d.open = open; });
    toast(open ? ('已展开全部 ' + $$('details.solution').length + ' 道解答') : '已折叠全部解答');
  }
  ['#expandAll', '#expandAllSide'].forEach(function (sel) {
    var el = $(sel); if (el) el.addEventListener('click', function () { setAllSolutions(true); });
  });
  ['#collapseAll', '#collapseAllSide'].forEach(function (sel) {
    var el = $(sel); if (el) el.addEventListener('click', function () { setAllSolutions(false); });
  });
  var hdrEl = $('.topbar');
  function syncTopbar() { if (hdrEl) document.documentElement.style.setProperty('--topbar-h', hdrEl.offsetHeight + 'px'); }
  syncTopbar(); window.addEventListener('load', syncTopbar); window.addEventListener('resize', syncTopbar);

  var baseSize = 16;
  try { baseSize = parseInt(localStorage.getItem('phys_font') || '16', 10) || 16; } catch (e) {}
  function applyFont(n) {
    n = Math.max(13, Math.min(22, n)); baseSize = n;
    document.documentElement.style.fontSize = n + 'px';
    try { localStorage.setItem('phys_font', String(n)); } catch (e) {}
  }
  applyFont(baseSize);
  $('#fontPlus').addEventListener('click', function () { applyFont(baseSize + 1); });
  $('#fontMinus').addEventListener('click', function () { applyFont(baseSize - 1); });

  $('#navToggle').addEventListener('click', function () { document.body.classList.toggle('nav-open'); });
  $('#overlay').addEventListener('click', function () { document.body.classList.remove('nav-open'); });
  var navClose = $('#navClose');
  if (navClose) navClose.addEventListener('click', function () { document.body.classList.remove('nav-open'); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') document.body.classList.remove('nav-open'); });
  $$('.sidebar a').forEach(function (a) {
    a.addEventListener('click', function () { if (window.innerWidth <= 980) document.body.classList.remove('nav-open'); });
  });

  var linkMap = {};
  $$('.side-kp').forEach(function (a) { linkMap[(a.getAttribute('href') || '').slice(1)] = a; });
  function setActive(id) {
    $$('.side-kp.active').forEach(function (a) { a.classList.remove('active'); });
    var a = linkMap[id]; if (a) a.classList.add('active');
  }
  if ('IntersectionObserver' in window) {
    var visible = {};
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { visible[en.target.id] = en.isIntersecting; });
      var ids = Object.keys(visible);
      for (var i = 0; i < ids.length; i++) { if (visible[ids[i]]) { setActive(ids[i]); break; } }
    }, { rootMargin: '-12% 0px -72% 0px', threshold: 0 });
    $$('section.kp').forEach(function (sec) { io.observe(sec); });
  }

  var toTop = $('#toTop'), pb = $('#progressBar');
  function onScroll() {
    var h = document.documentElement, y = h.scrollTop || document.body.scrollTop;
    var max = (h.scrollHeight - h.clientHeight) || 1;
    pb.style.width = Math.min(100, y / max * 100) + '%';
    if (y > 600) toTop.classList.add('show'); else toTop.classList.remove('show');
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });

  $$('.idx-tab').forEach(function (btn) {
    btn.addEventListener('click', function () {
      $$('.idx-tab.active').forEach(function (b) { b.classList.remove('active'); });
      $$('.idx-panel.active').forEach(function (p) { p.classList.remove('active'); });
      btn.classList.add('active');
      var p = document.getElementById('idx-' + btn.getAttribute('data-tab'));
      if (p) p.classList.add('active');
    });
  });

  var inp = $('#searchInput'), box = $('#searchResults'), sel = -1, curItems = [];
  function renderResults(list) {
    box.innerHTML = '';
    if (!list.length) {
      var d = document.createElement('div'); d.className = 'sr-empty';
      d.textContent = '未找到匹配项'; box.appendChild(d); box.hidden = false; return;
    }
    list.forEach(function (it) {
      var a = document.createElement('a'); a.href = it.h; a.className = 'sr-item';
      var k = document.createElement('span'); k.className = 'sr-kind k-' + it.k; k.textContent = it.k;
      var l = document.createElement('span'); l.textContent = it.l;
      a.appendChild(k); a.appendChild(l);
      if (it.d) { var dd = document.createElement('span'); dd.className = 'sr-d'; dd.textContent = it.d; a.appendChild(dd); }
      a.addEventListener('click', function () { box.hidden = true; inp.blur(); });
      box.appendChild(a);
    });
    box.hidden = false; sel = -1;
  }
  function doSearch() {
    var q = inp.value.trim().toLowerCase();
    if (!q) { box.hidden = true; curItems = []; return; }
    var toks = q.split(/\s+/);
    var list = SEARCH_DATA.filter(function (it) {
      var text = (it.l + ' ' + (it.d || '') + ' ' + (it.k || '')).toLowerCase();
      return toks.every(function (t) { return text.indexOf(t) >= 0; });
    });
    list.sort(function (a, b) {
      var w = { '知识点': 0, '例题': 1, '习题': 2 };
      return (w[a.k] - w[b.k]) || a.l.localeCompare(b.l, 'zh');
    });
    list = list.slice(0, 60);
    curItems = list; renderResults(list);
  }
  var st = null;
  inp.addEventListener('input', function () { clearTimeout(st); st = setTimeout(doSearch, 120); });
  inp.addEventListener('focus', function () { if (inp.value.trim()) doSearch(); });
  inp.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') { box.hidden = true; inp.blur(); return; }
    var items = $$('.sr-item', box); if (!items.length) return;
    if (ev.key === 'ArrowDown') { ev.preventDefault(); sel = Math.min(items.length - 1, sel + 1); }
    else if (ev.key === 'ArrowUp') { ev.preventDefault(); sel = Math.max(0, sel - 1); }
    else if (ev.key === 'Enter') { ev.preventDefault(); if (sel < 0) sel = 0; var a = items[sel]; if (a) a.click(); return; }
    else return;
    items.forEach(function (x, i) { x.classList.toggle('selected', i === sel); });
    if (items[sel]) items[sel].scrollIntoView({ block: 'nearest' });
  });
  document.addEventListener('click', function (ev) { if (!ev.target.closest('.searchbox')) box.hidden = true; });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === '/' && document.activeElement !== inp && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) {
      ev.preventDefault(); inp.focus(); inp.select();
    }
  });
})();
'''

HERO = '''
<section class="hero" id="top">
  <span class="hero-kicker">大学物理 · 全一册 · 第 1–11 章</span>
  <h1>大学物理（全一册）<br>期末复习资料</h1>
  <p class="hero-sub">力学 · 电磁学 · 振动与波 · 光学 ｜ 核心要点 · 教材例题详解 · 课件例题详解 · 课件习题与作业题详解</p>
  <div class="hero-stats">__STATS__</div>
  <div class="hero-cards">__CARDS__</div>
  <div class="hero-tips"><b>使用说明：</b>左侧为章—知识点目录导航（当前知识点自动高亮）；顶部搜索框支持按知识点、题号与关键词检索（按 / 快速聚焦，回车跳转）；所有题目的解答默认折叠，点击「显示解答」展开，也可用顶部按钮一键展开或折叠全部答案；「总索引」汇总全部知识点、例题、习题与 78 道作业题；右上角可调节字号；手机/平板可点左上角 ☰ 打开目录。范围说明：本资料覆盖第 1–11 章；第 12–15 章不收录；课件正文例题、各章补充例题、补充习题与 78 道作业题（含 2026 年 12 月补充作业）均已收录。</div>
</section>
'''

PAGE = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#1f4e79">
<title>大学物理（全一册）期末复习资料</title>
<meta name="description" content="大学物理（全一册）期末复习资料：第 1–11 章知识点核心要点、教材例题、课件例题、课件习题与作业题详解">
<style>__CSS__</style>
</head>
<body>
<div id="progress"><span id="progressBar"></span></div>
<header class="topbar">
  <button id="navToggle" class="icon-btn" aria-label="切换目录">☰</button>
  <a class="brand" href="#top">大学物理（全一册）期末复习资料</a>
  <nav class="ch-jump" aria-label="章节跳转">
    <a href="#ch1">力学（1–4）</a><a href="#ch5">电磁学（5–8）</a><a href="#ch9">振动·波动·光学（9–11）</a><a href="#index">索引</a>
  </nav>
  <div class="searchbox">
    <input id="searchInput" type="search" placeholder="搜索知识点 / 题号 / 关键词…（按 / 聚焦）" autocomplete="off">
    <div id="searchResults" class="search-results" hidden></div>
  </div>
  <div class="tools">
    <button id="expandAll" class="tool-btn" title="展开全部答案">展开全部答案</button>
    <button id="collapseAll" class="tool-btn" title="折叠全部答案">折叠全部答案</button>
    <button id="fontMinus" class="tool-btn" title="减小字号">A−</button>
    <button id="fontPlus" class="tool-btn" title="增大字号">A+</button>
  </div>
</header>
<div class="layout">
  <aside id="sidebar" class="sidebar" aria-label="目录导航">
    <div class="sidebar-head"><span>目录导航</span><button id="navClose" class="side-close" type="button" aria-label="关闭目录" title="关闭目录">✕</button></div>
    <div class="side-tools"><button id="expandAllSide" class="side-btn" type="button">展开全部答案</button><button id="collapseAllSide" class="side-btn" type="button">折叠全部答案</button></div>
    <div class="side-scroll">__SIDEBAR__</div>
  </aside>
  <div id="overlay" class="overlay"></div>
  <main id="content" class="content">
__HERO__
__INDEX__
__CHAPTERS__
  </main>
</div>
<button id="toTop" title="回到顶部" aria-label="回到顶部">↑</button>
<div id="toast" class="toast"></div>
<script>
const SEARCH_DATA = __SEARCH_JSON__;
__JS__
</script>
</body>
</html>
'''
