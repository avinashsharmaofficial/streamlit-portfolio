"""Avinash Sharma portfolio.  pip install -U streamlit  |  streamlit run portfolio_app.py"""
import streamlit as st

st.set_page_config(page_title="Avinash Sharma — Portfolio", page_icon="📊", layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Gochi+Hand&family=Caveat:wght@600;700&family=DM+Serif+Display&family=Inter:wght@400;600&family=JetBrains+Mono&display=swap');
:root{--red:#D84B37;--cream:#FBF3E4;--ink:#241F1C}
header,footer,#MainMenu,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important}
.stApp{background:#1A1A1A;color:var(--cream);font-family:Inter,sans-serif}
.block-container{max-width:980px!important;padding:1.5rem 2.5rem 6rem!important}
.nav{display:flex;justify-content:center;gap:2.2rem;font:700 1.6rem Caveat,cursive;padding:1rem 0 2rem}
.nav a{color:var(--cream)!important;text-decoration:none}.nav a:hover{color:var(--red)!important}
.card{background:var(--cream);color:var(--ink);border:4px solid var(--red);border-radius:24px;padding:2.2rem;margin-bottom:2.8rem;box-shadow:0 18px 40px #0007}
.grid-bg{background-image:linear-gradient(#d84b3724 1px,transparent 1px),linear-gradient(90deg,#d84b3724 1px,transparent 1px);background-size:24px 24px}
.two{display:grid;grid-template-columns:1.45fr 1fr;gap:1.6rem}.half{grid-template-columns:1fr 1fr}
.tx{width:fit-content;max-width:100%;white-space:nowrap;font-family:Caveat,cursive;font-weight:700}
.name{font-size:2.6rem}.title{font-size:2.1rem;color:var(--red);margin-bottom:1.2rem}
.headline{font:3.1rem/1.15 'DM Serif Display',serif;color:var(--red);margin:1rem 0}
#word{font-style:italic;border-bottom:4px dashed var(--red)}
.stat{background:#fff;border:2px solid var(--red);border-radius:14px;padding:.8rem;text-align:center;box-shadow:4px 4px 0 #d84b3738}
.num{font:2rem 'DM Serif Display',serif;color:var(--red)}
.notes{display:flex;flex-wrap:wrap;justify-content:center;gap:1.8rem}
.note{width:230px;padding:1.6rem 1.2rem;font:700 1.65rem/1.3 Caveat,cursive;background:#FFFDF7;box-shadow:6px 8px 18px #0003;rotate:-3deg;text-align:center}
.note:nth-child(2){rotate:2deg;background:#EAEAE6}.note:nth-child(3){rotate:-1.5deg;background:#E3D2BA}
.board{background-color:#141414;background-image:linear-gradient(#fff1 1px,transparent 1px),linear-gradient(90deg,#fff1 1px,transparent 1px);background-size:32px 32px;color:var(--cream)}
.work{background:var(--cream);color:var(--ink);border-radius:16px;padding:1.3rem;font-size:.88rem;line-height:1.55;transition:box-shadow .2s}
.work:hover{box-shadow:0 0 0 4px var(--red)}.work h4{font:1.25rem 'DM Serif Display',serif;color:var(--ink);padding:0}
.meta{color:var(--red);font:.75rem 'JetBrains Mono',monospace;margin:.3rem 0}
.pill{display:inline-block;font:.7rem 'JetBrains Mono',monospace;background:#EFE4D0;border-radius:6px;padding:.15rem .5rem;margin:3px}
.wall{display:flex;flex-wrap:wrap;gap:1.6rem;justify-content:center}
.poster{width:240px;background:#fff;color:var(--ink);border-radius:12px;padding:.8rem;box-shadow:0 10px 24px #0008;rotate:-4deg;font:700 1.3rem Caveat,cursive}
.poster:nth-child(even){rotate:3deg}
.bars{display:flex;align-items:flex-end;gap:6px;height:80px;margin-bottom:.5rem}
.bars i{flex:1;background:var(--red);border-radius:4px 4px 0 0;transform-origin:bottom;animation:grow 2.4s ease-in-out infinite alternate}
.bars i:nth-child(even){background:#9BB9D4;animation-delay:-1.2s}
@keyframes grow{from{transform:scaleY(.45)}}
.check{font:700 1.5rem Caveat,cursive;border-bottom:1px solid #d84b3748;padding:.5rem 0;cursor:pointer}
.check:before{content:"☐  "}.check.on:before{content:"☑  ";color:var(--red)}
.btn{display:inline-block;margin:1.2rem .6rem 0 0;padding:.5rem 1.6rem;border:2px solid var(--red);border-radius:10px;font:700 1.5rem Caveat,cursive;color:var(--red)!important;text-decoration:none}
.btn:hover{background:var(--red);color:var(--cream)!important}
.drag{cursor:grab;touch-action:none;user-select:none}
.doodle{position:fixed;width:64px;z-index:60;animation:float 4s ease-in-out infinite alternate}
.doodle:hover{animation:wig .35s infinite alternate}
@keyframes float{to{transform:translateY(-14px) rotate(6deg)}}@keyframes wig{from{transform:rotate(-12deg)}to{transform:rotate(12deg)}}
.stamps{position:fixed;top:0;bottom:0;width:36px;background:var(--red);z-index:55;overflow:hidden;font-size:17px;text-align:center}
.stamps b{display:block;margin:6px 4px;border:1px dashed var(--cream);border-radius:5px;color:var(--cream);line-height:28px}
#fx{position:fixed;inset:0;width:100vw;height:100vh;pointer-events:none;z-index:999999}
@media(max-width:1200px){.doodle{display:none}}
@media(max-width:700px){.two,.half{grid-template-columns:1fr}.headline{font-size:2.2rem}}
*{box-sizing:border-box}html{background:#1A1A1A;color-scheme:dark}body{margin:0;position:relative;line-height:1.6;overflow-x:hidden}
.block-container{margin:0 auto}
.book{background:var(--red);border-radius:32px;padding:11px 14px;margin-bottom:2.8rem}
.book .card{margin:0;border:0;box-shadow:none;background-color:#F1E3D0}
.book .page1{border-radius:22px 22px 4px 4px;box-shadow:inset 0 -22px 20px -16px #0005;align-items:center;min-height:430px}
.book .page2{border-radius:4px 4px 22px 22px}
.ribbon{height:11px;margin:-5px -42px;background:var(--red);position:relative;rotate:-.5deg;border-radius:6px}
.name{color:var(--red);font:3rem 'Gochi Hand',cursive}
.role{font:1.6rem 'Instrument Serif',serif;color:var(--red)}
.headline{font:3.6rem/1.05 'Instrument Serif',serif}
#word{font-family:'Gochi Hand',cursive;font-style:normal;border:0}
.art{width:100%}
.four{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin-bottom:2.8rem;color:var(--ink)}
.board{position:relative;border:2px solid var(--cream);box-shadow:-12px 16px 0 var(--red),0 30px 50px #0009;rotate:-.3deg}
.board:before,.board:after{content:"";position:absolute;background:repeating-linear-gradient(90deg,#fff7 0 1px,transparent 1px 16px);left:24px;right:24px;top:7px;height:8px}
.board:after{top:auto;bottom:7px}
.poster{width:250px}.donut{height:80px;width:80px;margin:0 auto .5rem;border-radius:50%;background:conic-gradient(var(--red) 0 62%,#9BB9D4 0 85%,#E3D2BA 0);mask:radial-gradient(transparent 38%,#000 40%);animation:spin 9s linear infinite}
.rows{height:80px;margin-bottom:.5rem;background:repeating-linear-gradient(#EFE4D0 0 12px,#fff 12px 20px)}
@keyframes spin{to{rotate:360deg}}
.caption{text-align:right;font:1.3rem 'Gochi Hand',cursive;margin-top:1.4rem}
.polaroid{width:170px;margin:-1rem auto 2.8rem;background:var(--cream);color:var(--red);padding:12px;text-align:center;font:1.8rem 'Gochi Hand',cursive;rotate:3deg;outline:2px dashed var(--red);outline-offset:6px}
.polaroid div{background:var(--red);color:var(--cream);font-size:3.5rem;padding:1.2rem 0}
.frame{border:5px solid var(--red);border-radius:22px 9px 26px 12px;rotate:.8deg;padding:1.4rem;text-align:center;align-self:center;overflow-wrap:anywhere}
.doodle{position:absolute;width:78px}
@media(max-width:700px){.four{grid-template-columns:1fr 1fr}}
</style>
"""

stats = [("23", "Zones managed"), ("100+", "Distributors"), ("2L+", "Rows processed"), ("20K", "Units repatriated")]
jobs = [
    ("Executive — Regenvo Mobile Pvt. Ltd. (Vivo-UP)", "Feb 2026 – Present · Lucknow (On-site)",
     ["Managed end-to-end MIS reporting across <b>23 zones</b> (daily, weekly, monthly &amp; ad-hoc).",
      "Monitored sales, inventory and distribution across <b>100+ distributors</b>.",
      "Built <b>8–10 KPI dashboards</b> and analyzed datasets with <b>2 lakh+ rows</b>.",
      "Developed Python reporting automation tools and reusable apps to cut manual effort."],
     "ERP|Advanced Excel|Python|Pandas|CusTkinter|KPI Monitoring"),
    ("Management Trainee — V-Bazaar Retail Pvt. Ltd.", "June 2025 – Feb 2026 · Gurugram (On-site)",
     ["Governed warehouse MIS operations and tracked stock pipelines for inventory accuracy.",
      "Optimized store allocation using historical regional sales data to boost turnover.",
      "Sole lead on a <b>20,000-unit reverse-logistics project</b>, repatriating aged stock in 20 days.",
      "Consolidated vehicle routing with return pickups to reduce transport costs."],
     "SCM|WMS|ERP|Inventory Control|Stock Allocation|Python"),
    ("Universal Sales Reporting &amp; Build Automation Suite", "Aug 2026 – Sept 2026 · Regenvo Mobile",
     ["Multithreaded GUI (customtkinter, openpyxl) splitting multi-sheet Excel reports by headers, preserving styles, merges, conditional formatting &amp; remapped formulas.",
      "One-click Python workflow to process 2–3 raw files and refresh dashboards without VBA.",
      "Drag-and-drop PyInstaller GUI compiler with live logs, icon picker &amp; config locking."],
     "openpyxl|customtkinter|threading|PyInstaller|ETL"),
    ("Summer GRT Inter-Transfer &amp; Cost Reduction", "Sept 2025 – Oct 2025 · V-Bazaar Retail",
     ["Sole lead on summer GRT optimization, streamlining transit routes to cut redundant freight.",
      "Audited incoming seasonal shipments and standardized package sorting.",
      "Aligned retail and warehouse teams to minimize inter-store transfer costs and discrepancies."],
     "LOGIC ERP|WMS|Route Optimization|Audits"),
]
cards = "".join(
    f'<div class="work"><h4>{t}</h4><div class="meta">{m}</div><ul>{"".join(f"<li>{x}</li>" for x in pts)}</ul>'
    f'{"".join(f"<span class=pill>{p}</span>" for p in tags.split("|"))}</div>'
    for t, m, pts, tags in jobs)
stat_html = "".join(f'<div class="stat"><div class="num">{n}</div>{label}</div>' for n, label in stats)
bars = "".join(f"<i style=height:{h}%></i>" for h in (50, 80, 65, 95, 70))
posters = "".join(f'<div class="poster drag">{art}{name}</div>' for art, name in [
    (f'<div class="bars">{bars}</div>', "KPI dashboards"), ('<div class="rows"></div>', "Excel report splitter"),
    ('<div class="donut"></div>', "One-click refresh"), ('<div class="rows"></div>', "EXE build compiler"),
    ('<div class="donut"></div>', "Stock allocation"), (f'<div class="bars">{bars}</div>', "Reverse logistics")])

PAGE = f"""
<div class="nav"><a href="#about">About</a><a href="#work">Work</a><a href="#skills">Skills</a><a href="#connect">Connect</a></div>
<div class="book"><div id="about" class="card grid-bg two page1">
 <div><div class="tx name">Avinash Sharma</div><div class="role">MIS Executive · Data Analytics</div>
  <div class="headline">Data should<br>feel <span id="word">actionable</span></div>
  <div class="role" style="font-size:1.15rem">Lucknow, India • GMT +5:30</div></div>
 <div><svg class="art" viewBox="0 0 320 250" fill="none" stroke="#D84B37" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
<path d="M70 210V36q0-6 6-6h168q6 0 6 6v174M70 54h180M80 42h4M92 42h4M104 42h4M140 42h50M92 138h122M97 138v-30h18v30M128 138V92h18v46M159 138V78h18v60M96 92l34-17 22 6 36-23h-13m13 0v12"/>
<path d="M196 30q0-19 17-19 11 0 13 11l10 3-10 4q-5 9-22 6M205 30l-3 0M217 19h.1M216 140q14-18 30-2M224 151h.1M237 151h.1M223 159q8 7 15 0M203 232q3-55 27-60 25 4 29 60"/><circle cx="231" cy="150" r="18"/>
<path fill="#F1E3D0" d="M160 160l42-6 8 52-42 6z"/><path d="M169 173l26-4M171 185l26-4M173 197l18-3"/>
<path d="M46 232q-38-22-28-70 36 18 28 70q-4-60 30-82 14 48-30 82q28-36 60-24-16 34-60 24M46 232L26 176M104 232v-32h46v32M127 200v13M10 232h300M250 232q4-26 24-12 20-16 34 12M286 222v-42"/><circle cx="286" cy="170" r="10"/><circle cx="286" cy="170" r="2"/></svg></div></div>
<div class="ribbon"></div>
<div class="card page2"><div class="tx title">3 things I strongly believe in</div><div class="notes">
 <div class="note drag">Audit accuracy before you automate.</div><div class="note drag">Dashboards should drive decisions.</div><div class="note drag">Build SOPs teams actually adopt.</div></div></div></div>
<div class="four">{stat_html}</div>
<div class="card"><div class="tx title">About me</div>Business Analytics post-graduate with over a year of experience in MIS reporting, inventory allocation and supply chain optimization across retail and mobile distribution. Focused on KPI scorecards, ERP/WMS/Excel workflows and Python automation tools built for team-wide adoption.<br><b>IBM Certified Business Analyst (2025) · MBA (Business Analytics &amp; Marketing)</b></div>
<div id="work" class="card board"><div class="tx title">Experience &amp; Featured Work</div><div class="two half">{cards}</div></div>
<div class="card board"><div class="wall">{posters}</div><div class="caption">Audit first, then automate.</div></div>
<div class="polaroid drag"><div>AS</div>Avinash</div>
<div id="skills" class="two half">
 <div class="card"><div class="tx title">Skills &amp; Toolkit</div><b>Tools:</b> Advanced MS Excel (Visualization &amp; Automation), PowerPoint Advanced, Power BI, Python (Pandas, Selenium, CusTkinter, OS), SQL Basics, ERP (Logic, V-Work)<br><b>Automation &amp; AI:</b> Python scripting, Excel automation, Gen AI tools<br><b>Business:</b> MIS Reporting, Analytics, Inventory &amp; SCM, Process Optimization, Stakeholder Communication, UAT, Requirement Gathering<br><b>Documentation:</b> BRD, FRD, SOPs, SWIs</div>
 <div class="card"><div class="tx title">Education &amp; Certs</div><b>MBA — Business Analytics &amp; Marketing</b><br>Shri Ramswaroop Memorial University · 2023–2025 · CGPA 7.5<br><br><b>BBA — HR &amp; Finance</b><br>Dr. Shakuntala Misra National University · 2019–2022 · CGPA 6.5<br><br><b>PCM</b> · Lucknow Model Public Inter College<br><b>Cert:</b> IBM Certified Business Analyst (April 2025)</div>
</div>
<div id="connect" class="card two"><div><div class="tx title">What I look for</div>
 <div class="check">Impactful MIS &amp; analytics work</div><div class="check">Workflow &amp; Python automation</div><div class="check">Collaborative, data-driven teams</div>
 <a class="btn" href="mailto:avinashsharma.official3@gmail.com" target="_blank">Let's chat!</a><a class="btn" href="https://www.linkedin.com" target="_blank">LinkedIn</a></div>
 <div class="frame"><div class="num">AS</div>+91 8932081535<br><span style="font-size:1.1rem">avinashsharma.official3@gmail.com</span><br>Lucknow, India</div></div>
<div style="text-align:center"><div class="meta">✦ Built with Streamlit · Lucknow, Uttar Pradesh, India ✦</div><div class="tx title" style="margin:auto;font-size:2.6rem">Avinash Sharma</div></div>
"""

FX = r"""
<script>
(() => {
if (window.__fx) return; window.__fx = true;
const make = (tag, cls, html='') => { const e=document.createElement(tag); e.className=cls; e.innerHTML=html; document.body.appendChild(e); return e; };

// side stamp borders
['left','right'].forEach(side => {
  const icons=['✿','❖','☻','✦','➤','❀','▣','♨'];
  make('div','stamps',Array.from({length:60},(_,i)=>`<b>${icons[i%8]}</b>`).join('')).style[side]='0';
});
// hand-drawn doodles (draggable)
[['M6 42V6M6 42h36M12 34l9-10 7 5 12-17',8,18],
 ['M10 18h24v14a10 10 0 01-10 10h-4a10 10 0 01-10-10zM34 22h4a5 5 0 010 10h-4M17 12q-3-4 0-8M26 12q-3-4 0-8',7,52],
 ['M4 22L44 6 34 42 24 30zM24 30L44 6M24 30v10l6-6',9,80],
 ['M8 16l16-8 16 8v18l-16 8-16-8zM8 16l16 8 16-8M24 24v18',89,22],
 ['M10 8h28v22H10zM4 40l6-10h28l6 10zM18 17v2M30 17v2M19 24q5 3 10 0',88,55],
 ['M24 6l5 12 13 1-10 9 3 13-11-7-11 7 3-13-10-9 13-1z',90,82]
].forEach(([d,x,y],i) => {
  const e=make('div','doodle drag',`<svg viewBox="0 0 48 48" fill="none" stroke="#FBF3E4" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${d}"/></svg>`);
  e.style.left=(i%2?85:7)+'vw'; e.style.top=(190+Math.floor(i/2)*650+(i%2)*100)+'px'; e.style.animationDelay=-i+'s';
});

// drag, clicks, spidey-sense
let drag=null; const bursts=[];
document.addEventListener('pointerdown', ev => {
  bursts.push({x:ev.clientX, y:ev.clientY, t:performance.now()});
  const el=ev.target.closest('.drag');
  if (el) { const d=el._d||(el._d={x:0,y:0}); drag={el,d,x:ev.clientX-d.x,y:ev.clientY-d.y}; ev.preventDefault(); }
});
document.addEventListener('pointermove', ev => {
  if (!drag) return;
  drag.d.x=ev.clientX-drag.x; drag.d.y=ev.clientY-drag.y;
  drag.el.style.translate=`${drag.d.x}px ${drag.d.y}px`;
});
['pointerup','pointercancel'].forEach(n => document.addEventListener(n, ()=>drag=null));
document.addEventListener('click', ev => {
  const c=ev.target.closest('.check'); if (c) c.classList.toggle('on');
  const a=ev.target.closest('.nav a');
  if (a) { ev.preventDefault(); document.getElementById(a.getAttribute('href').split('#').pop().replace('user-content-',''))?.scrollIntoView({behavior:'smooth'}); }
});

// rotating headline word
const words=['actionable','accurate','automated','reliable']; let wi=0, len=words[0].length, dir=-1, wait=20;
setInterval(() => {
  const el=document.getElementById('word'); if (!el || wait-->0) return;
  len+=dir;
  if (len===0) { dir=1; wi=(wi+1)%words.length; }
  el.textContent=words[wi].slice(0,len)||'\u00a0';
  if (dir===1 && len===words[wi].length) { dir=-1; wait=20; }
}, 90);
// count-up stats
setTimeout(() => document.querySelectorAll('.num').forEach(el => {
  const m=el.textContent.match(/^(\d+)(.*)$/); if (!m) return;
  const t0=performance.now(), step=t => { const p=Math.min(1,(t-t0)/1500); el.textContent=Math.round(m[1]*p)+m[2]; if (p<1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}), 300);

// ---------- snow that piles up ----------
const cv=make('canvas',''); cv.id='fx'; const g=cv.getContext('2d');
let W, H; const resize=() => { const r=Math.min(devicePixelRatio,1.5); W=innerWidth; H=innerHeight; cv.width=W*r; cv.height=H*r; g.setTransform(r,0,0,r,0,0); };
resize(); addEventListener('resize',resize);
const CW=4, piles=new Map();   // lives in memory: cleared only on refresh / close
const SEL=['.name','.title','.nav a','.headline','.card','.stat','.note','.work','.poster','.btn','.doodle','.ribbon','.frame','.polaroid'];
let targets=[];
const scan=() => targets=SEL.flatMap(s => [...document.querySelectorAll(s)].map((el,i) => ({el,key:s+i,text:el.matches('.tx,.nav a')})));
scan(); setInterval(scan,1000);
document.fonts.ready.then(()=>piles.forEach(p=>p.stale=true));

// top edge of each letter, so snow follows the shape of the text
function shape(el,w,n) {
  const h=Math.ceil(el.offsetHeight), c=document.createElement('canvas'); c.width=w; c.height=h;
  const x=c.getContext('2d',{willReadFrequently:true}), s=getComputedStyle(el);
  x.font=`${s.fontWeight} ${s.fontSize} ${s.fontFamily}`; x.textBaseline='middle'; x.fillText(el.textContent.trim(),0,h/2);
  const data=x.getImageData(0,0,w,h).data, off=new Int16Array(n).fill(-1);
  for (let i=0;i<n;i++) { const px=Math.min(w-1,i*CW+2); for (let y=0;y<h;y++) if (data[(y*w+px)*4+3]>80) { off[i]=y; break; } }
  return off;
}
function pileFor(t,w) {
  const n=Math.ceil(w/CW); let p=piles.get(t.key);
  if (!p || p.n!==n || p.stale) {
    const old=p; p={n, h:new Float32Array(n), off:t.text?shape(t.el,Math.ceil(w),n):new Int16Array(n)};
    if (old) for (let i=0;i<n;i++) p.h[i]=old.h[Math.floor(i*old.n/n)];
    piles.set(t.key,p);
  }
  return p;
}
const spawn=(f={},top=true) => Object.assign(f,{x:Math.random()*W, y:top?-10:Math.random()*H, r:1+Math.random()*2.2, v:35+Math.random()*65, a:Math.random()*6.28});
const flakes=Array.from({length:240},()=>spawn({},false));
const add=(p,i,v,max) => { if (i>=0 && i<p.n && p.off[i]>=0) p.h[i]=Math.min(max,p.h[i]+v); };

let last=performance.now();
function frame(now) {
  const dt=Math.min(.05,(now-last)/1000); last=now;
  g.clearRect(0,0,W,H);
  const live=[{x:0,y:H,w:W,p:pileFor({key:'floor'},W),max:40,stick:1}];
  for (const t of targets) {
    const r=t.el.getBoundingClientRect();
    if (r.width<8 || r.bottom<0 || r.top>H) continue;
    live.push({x:r.left,y:r.top,w:r.width,p:pileFor(t,r.width),max:t.text?9:18,stick:t.text?.6:.18});
  }
  g.beginPath();
  for (const f of flakes) {
    const prev=f.y; f.y+=f.v*dt; f.a+=dt*2; f.x+=Math.sin(f.a)*12*dt;
    for (const s of live) {
      const i=Math.floor((f.x-s.x)/CW);
      if (i<0 || i>=s.p.n || s.p.off[i]<0 || s.p.h[i]>=s.max) continue;
      const top=s.y+s.p.off[i]-s.p.h[i];
      if (prev<top && f.y>=top && Math.random()<s.stick) {
        add(s.p,i,f.r*.8,s.max); add(s.p,i-1,f.r*.4,s.max); add(s.p,i+1,f.r*.4,s.max);
        spawn(f); break;
      }
    }
    if (f.y>H+8) spawn(f);
    g.moveTo(f.x+f.r,f.y); g.arc(f.x,f.y,f.r,0,6.29);
  }
  // settled snow
  for (const s of live) for (let i=0;i<s.p.n;i++) {
    const h=s.p.h[i]; if (h<=0) continue;
    const x=s.x+i*CW+2, y=s.y+s.p.off[i], r=Math.min(3.2,1+h/2);
    g.rect(x-2.5,y-h,5,h); g.moveTo(x+r,y-h); g.arc(x,y-h,r,0,6.29);
  }
  g.shadowColor='#6f93b5'; g.shadowBlur=2; g.fillStyle='#fff'; g.fill(); g.shadowBlur=0;

  // spidey-sense: three shaking zig-zag lines above the cursor
  g.lineCap=g.lineJoin='round';
  for (let k=bursts.length-1;k>=0;k--) {
    const b=bursts[k], age=(now-b.t)/700;
    if (age>=1) { bursts.splice(k,1); continue; }
    g.globalAlpha=1-age*age; g.beginPath();
    for (const ang of [-2.3,-1.571,-.84]) {
      for (let j=0;j<=5;j++) {
        const d=14+j*7, side=(j%2?4:-4)*Math.sin(now/22+j), jit=Math.sin(now/17+ang*9)*1.8;
        const x=b.x+Math.cos(ang)*d-Math.sin(ang)*side+jit, y=b.y+Math.sin(ang)*d+Math.cos(ang)*side;
        j ? g.lineTo(x,y) : g.moveTo(x,y);
      }
    }
    g.strokeStyle='#FBF3E4'; g.lineWidth=6; g.stroke();
    g.strokeStyle='#D84B37'; g.lineWidth=3; g.stroke(); g.globalAlpha=1;
  }
  requestAnimationFrame(frame);   // runs at your screen's refresh rate
}
requestAnimationFrame(frame);
})();
</script>
"""

# Everything runs inside one full-screen iframe, so Streamlit cannot strip the SVG or skip the script
DOC = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
       + CSS + '</head><body class="stApp"><div class="block-container">' + PAGE + '</div>' + FX + '</body></html>')

st.html("<style>header,footer,[data-testid=stToolbar],[data-testid=stDecoration]{display:none!important}.stApp{background:#1A1A1A}"
        "iframe{position:fixed!important;top:0;left:0;width:100vw!important;height:100dvh!important;border:0;z-index:999}</style>")
if hasattr(st, "iframe"):
    st.iframe(DOC, height=800)
else:
    import streamlit.components.v1 as components
    components.html(DOC, height=800, scrolling=True)
