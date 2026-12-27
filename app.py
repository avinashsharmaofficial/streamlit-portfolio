"""Portfolio (Digital Edge Cinematic Edition).
Run: streamlit run app.py
Optional: place your personal photo as 'photo.jpg' beside this file.
"""

import base64
import json
import logging
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import streamlit as st

# ==============================================================================
# CONFIGURATION — EDIT YOUR DETAILS HERE
# ==============================================================================
NAME = "Avinash Sharma"
TAGLINE = "Business Analytics • MIS Automation • Data Strategy"
HERO_SUBTITLE = (
    "Turning complex operational datasets into executive decisions, "
    "automated workflows, and high-impact digital experiences."
)

LINKS = {
    "gmail": "avinashsharma.official3@gmail.com",
    "linkedin": "",
    "github": "",
    "x": "",
}

TEXT = {
    "home": "Welcome to my digital workspace.",
    "blog": "Insights on analytics, Python automation, and modern BI workflows will appear here.",
    "talks": "Presentations, workshops, and case studies coming soon.",
    "projects": (
        "Universal Sales Reporting & Dashboard Automation Suite\n"
        "Automated daily and weekly zonal MIS reporting pipelines using Python "
        "(openpyxl, customtkinter, PyInstaller) to cut manual processing time dramatically."
    ),
    "about": (
        "MIS Executive & MBA in Business Analytics and Marketing. "
        "Focused on channel analytics, inventory optimization, SQL/Power BI reporting, "
        "and building reliable Python automation tools."
    ),
}

# Personal photo path (relative to app.py)
PHOTO_PATH = Path(__file__).with_name("photo.jpg")

# Automatic refresh interval (default: 120 minutes / 2 hours)
REFRESH_INTERVAL_MINUTES = 120
REFRESH_INTERVAL_SECONDS = REFRESH_INTERVAL_MINUTES * 60
# ==============================================================================

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("portfolio")

st.set_page_config(
    page_title=f"{NAME} | Portfolio",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def _load_photo_data_uri(path: Path) -> str:
    """Safely read local photo.jpg as a base64 data URI."""
    try:
        if path.exists() and path.is_file():
            ext = path.suffix.lower().lstrip(".")
            mime = "jpeg" if ext in ("jpg", "jpeg") else ext
            encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
            return f"data:image/{mime};base64,{encoded}"
    except Exception as exc:
        logger.warning("Failed to load personal photo from %s: %s", path, exc)
    return ""


def _fetch_dynamic_data() -> dict:
    """
    Hook for refreshing dynamic portfolio data (e.g., GitHub API, feeds, metrics).
    Currently returns verified local configuration and photo status without fake data.
    """
    return {
        "name": NAME,
        "tagline": TAGLINE,
        "hero_subtitle": HERO_SUBTITLE,
        "links": LINKS,
        "text": TEXT,
        "photo": _load_photo_data_uri(PHOTO_PATH),
    }


def _get_refresh_state() -> dict:
    """Initialize thread-safe refresh state stored in Streamlit resource cache."""
    return {
        "lock": threading.Lock(),
        "data": _fetch_dynamic_data(),
        "last_updated": datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z"),
        "last_updated_ts": time.time(),
        "last_status": "ok",
        "last_error": "",
    }


@st.cache_resource
def get_shared_state() -> dict:
    return _get_refresh_state()


def refresh_data_if_due(force: bool = False) -> dict:
    """
    Refresh portfolio data if the configured interval has elapsed (or forced).
    Prevents overlapping refreshes via a non-blocking lock.
    Preserves previous data if an error occurs.
    """
    state = get_shared_state()
    now = time.time()
    elapsed = now - state["last_updated_ts"]

    if not force and elapsed < REFRESH_INTERVAL_SECONDS:
        return state

    acquired = state["lock"].acquire(blocking=False)
    if not acquired:
        logger.info("Refresh skipped: another refresh operation is already running.")
        return state

    try:
        logger.info("Starting scheduled portfolio data refresh (force=%s)...", force)
        new_data = _fetch_dynamic_data()
        state["data"] = new_data
        state["last_updated"] = (
            datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
        )
        state["last_updated_ts"] = time.time()
        state["last_status"] = "ok"
        state["last_error"] = ""
        logger.info("Portfolio refresh completed successfully at %s.", state["last_updated"])
    except Exception as exc:
        state["last_status"] = "error"
        state["last_error"] = str(exc)
        logger.error("Portfolio refresh failed (keeping previous data): %s", exc)
    finally:
        state["lock"].release()

    return state


# Run automatic 2-hour check on each render/rerun
shared_state = refresh_data_if_due(force=False)
cfg_payload = {
    **shared_state["data"],
    "refresh": {
        "interval_minutes": REFRESH_INTERVAL_MINUTES,
        "interval_ms": REFRESH_INTERVAL_SECONDS * 1000,
        "last_updated": shared_state["last_updated"],
        "status": shared_state["last_status"],
        "error": shared_state["last_error"],
    },
}

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Portfolio</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Montserrat:ital,wght@0,700;0,800;1,800;1,900&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg-deep:#03060c;
  --bg-navy:#071326;
  --bg-card:rgba(10,20,38,0.62);
  --border-subtle:rgba(45,212,191,0.16);
  --border-strong:rgba(45,212,191,0.45);
  --teal:#14b8a6;
  --teal-bright:#2dd4bf;
  --cyan:#38bdf8;
  --text-main:#f1f5f9;
  --text-muted:#94a3b8;
  --ease:cubic-bezier(0.22,1,0.36,1);
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;color-scheme:dark;background:var(--bg-deep)}
body{
  font-family:'Inter',system-ui,-apple-system,sans-serif;
  color:var(--text-main);
  background:var(--bg-deep);
  overflow-x:hidden;
  line-height:1.65;
  -webkit-font-smoothing:antialiased;
}

/* ===== INTERACTIVE CINEMATIC BACKGROUND ===== */
.bg-stage{
  position:fixed;inset:0;z-index:-2;overflow:hidden;pointer-events:none;
  background:radial-gradient(circle at 20% 20%, #0a1f38 0%, #040914 48%, #020408 100%);
}
.bg-layer{
  position:absolute;inset:-10%;will-change:transform;transition:transform 0.25s var(--ease);
}
.orb{
  position:absolute;border-radius:50%;filter:blur(90px);opacity:0.42;
}
.orb-1{
  width:52vw;height:52vw;top:-14%;left:-10%;
  background:radial-gradient(circle, rgba(20,184,166,0.55) 0%, rgba(7,19,38,0) 70%);
  animation:drift1 18s ease-in-out infinite alternate;
}
.orb-2{
  width:46vw;height:46vw;bottom:-18%;right:-8%;
  background:radial-gradient(circle, rgba(56,189,248,0.42) 0%, rgba(3,6,12,0) 70%);
  animation:drift2 22s ease-in-out infinite alternate;
}
.orb-3{
  width:34vw;height:34vw;top:38%;left:45%;
  background:radial-gradient(circle, rgba(45,212,191,0.28) 0%, rgba(3,6,12,0) 70%);
}
@keyframes drift1{0%{transform:translate(0,0) scale(1)}100%{transform:translate(6vw,4vh) scale(1.12)}}
@keyframes drift2{0%{transform:translate(0,0) scale(1)}100%{transform:translate(-5vw,-6vh) scale(1.08)}}
.bg-grid{
  position:absolute;inset:-5%;
  background-image:
    linear-gradient(rgba(45,212,191,0.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(45,212,191,0.045) 1px, transparent 1px);
  background-size:64px 64px;
  mask-image:radial-gradient(ellipse at 50% 45%, #000 35%, transparent 80%);
  -webkit-mask-image:radial-gradient(ellipse at 50% 45%, #000 35%, transparent 80%);
}
#bg-canvas{
  position:fixed;inset:0;width:100vw;height:100vh;z-index:-1;pointer-events:none;
}
.cursor-glow{
  position:fixed;width:420px;height:420px;border-radius:50%;pointer-events:none;z-index:-1;
  background:radial-gradient(circle, rgba(45,212,191,0.12) 0%, transparent 65%);
  transform:translate(-50%,-50%);transition:opacity .4s ease;opacity:0;
}

/* ===== NAVIGATION ===== */
.nav-wrap{
  position:fixed;top:16px;left:0;right:0;z-index:50;
  display:flex;justify-content:center;padding:0 18px;
}
.nav{
  width:min(1180px,100%);
  display:flex;align-items:center;gap:10px;flex-wrap:wrap;
  padding:12px 22px;
  background:rgba(4,10,20,0.72);
  backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);
  border:1px solid var(--border-subtle);
  border-radius:999px;
  box-shadow:0 16px 40px rgba(0,0,0,0.45);
}
.brand{
  font-family:'Montserrat',sans-serif;font-weight:900;font-style:italic;
  font-size:1.1rem;letter-spacing:0.08em;text-transform:uppercase;
  color:#fff;margin-right:auto;text-decoration:none;
  display:flex;align-items:center;gap:8px;
}
.brand-dot{
  width:8px;height:8px;border-radius:50%;background:var(--teal-bright);
  box-shadow:0 0 12px var(--teal-bright);
}
.tabs{display:flex;align-items:center;gap:4px;flex-wrap:wrap}
.tabs a{
  font-family:'Space Grotesk',sans-serif;font-size:0.82rem;font-weight:500;
  letter-spacing:0.08em;text-transform:uppercase;text-decoration:none;
  color:var(--text-muted);padding:7px 13px;border-radius:999px;
  transition:color .25s, background .25s, border-color .25s;
  border:1px solid transparent;
}
.tabs a:hover{color:#fff}
.tabs a.on{
  color:#fff;background:rgba(20,184,166,0.16);border-color:var(--border-strong);
}
#q{
  background:rgba(255,255,255,0.04);border:1px solid var(--border-subtle);
  border-radius:999px;padding:7px 14px;color:var(--text-main);
  font-size:0.82rem;width:155px;outline:none;transition:border-color .25s, width .25s;
}
#q:focus{border-color:var(--teal-bright);width:190px}
#q::placeholder{color:var(--text-muted)}

/* ===== FLOATING SOCIAL RAIL ===== */
.social-rail{
  position:fixed;right:24px;top:50%;transform:translateY(-50%);
  z-index:40;display:flex;flex-direction:column;gap:12px;
}
.social-rail a{
  width:42px;height:42px;border-radius:50%;
  display:grid;place-items:center;
  background:rgba(7,19,38,0.72);border:1px solid var(--border-subtle);
  backdrop-filter:blur(10px);color:var(--text-muted);text-decoration:none;
  font-family:'Space Grotesk',sans-serif;font-size:0.78rem;font-weight:700;
  transition:transform .25s var(--ease), color .25s, border-color .25s, box-shadow .25s;
}
.social-rail a:hover{
  transform:translateX(-4px) scale(1.06);
  color:#fff;border-color:var(--teal-bright);
  box-shadow:0 0 18px rgba(45,212,191,0.3);
}

/* ===== SECTIONS & LAYOUT ===== */
main{position:relative;z-index:1}
section{
  max-width:1180px;margin:0 auto;padding:120px 28px 80px;
}
.hero{
  min-height:100vh;display:flex;flex-direction:column;justify-content:center;
  padding-top:140px;padding-bottom:80px;
}
.eyebrow{
  font-family:'Space Grotesk',sans-serif;font-size:0.82rem;font-weight:700;
  letter-spacing:0.22em;text-transform:uppercase;color:var(--teal-bright);
  margin-bottom:18px;display:flex;align-items:center;gap:12px;
}
.eyebrow::before{
  content:'';width:34px;height:2px;background:var(--teal-bright);
  box-shadow:0 0 10px var(--teal-bright);
}
.hero-title{
  font-family:'Montserrat',sans-serif;font-weight:900;font-style:italic;
  text-transform:uppercase;line-height:0.95;letter-spacing:-0.02em;
  font-size:clamp(3.1rem, 8.8vw, 7.2rem);
  background:linear-gradient(125deg, #ffffff 22%, #99f6e4 62%, #38bdf8 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  margin-bottom:24px;
}
.hero-sub{
  max-width:640px;font-size:clamp(1.02rem, 1.8vw, 1.25rem);
  color:var(--text-muted);font-weight:300;margin-bottom:36px;
}
.hero-cta{display:flex;flex-wrap:wrap;gap:14px;align-items:center}
.btn{
  font-family:'Space Grotesk',sans-serif;font-weight:700;font-size:0.88rem;
  letter-spacing:0.1em;text-transform:uppercase;text-decoration:none;
  padding:14px 28px;border-radius:999px;cursor:pointer;border:1px solid transparent;
  transition:transform .25s var(--ease), box-shadow .25s, background .25s, border-color .25s;
}
.btn-primary{
  background:linear-gradient(120deg, var(--teal), var(--cyan));
  color:#030712;box-shadow:0 10px 28px rgba(20,184,166,0.32);
}
.btn-primary:hover{
  transform:translateY(-2px);box-shadow:0 16px 36px rgba(45,212,191,0.45);
}
.btn-ghost{
  background:rgba(255,255,255,0.04);color:#fff;border-color:var(--border-subtle);
}
.btn-ghost:hover{
  border-color:var(--teal-bright);background:rgba(45,212,191,0.1);transform:translateY(-2px);
}

.section-head{margin-bottom:40px}
.section-kicker{
  font-family:'Space Grotesk',sans-serif;font-size:0.78rem;letter-spacing:0.2em;
  text-transform:uppercase;color:var(--teal-bright);margin-bottom:8px;
}
.section-title{
  font-family:'Montserrat',sans-serif;font-weight:800;font-style:italic;
  text-transform:uppercase;letter-spacing:0.01em;
  font-size:clamp(2rem, 4.4vw, 3.2rem);color:#fff;
}

/* ===== CARDS & GRID ===== */
.card{
  background:var(--bg-card);
  backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
  border:1px solid var(--border-subtle);border-radius:20px;
  padding:28px;
  transition:transform .35s var(--ease), border-color .35s, box-shadow .35s;
}
.card:hover{
  transform:translateY(-4px);border-color:var(--border-strong);
  box-shadow:0 20px 44px rgba(0,0,0,0.45), 0 0 24px rgba(20,184,166,0.08);
}
.grid-2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.pre{white-space:pre-wrap;color:var(--text-muted);font-size:1.02rem;line-height:1.78}
.edu-role{
  font-family:'Space Grotesk',sans-serif;font-size:1.15rem;font-weight:700;
  color:#fff;margin-bottom:6px;
}
.edu-meta{color:var(--teal-bright);font-size:0.9rem;font-weight:500}

/* ===== ABOUT & PERSONAL PHOTO SECTION ===== */
.about-grid{
  display:grid;grid-template-columns:1.25fr 0.75fr;gap:36px;align-items:center;
}
.photo-card{
  position:relative;border-radius:24px;padding:10px;
  background:linear-gradient(145deg, rgba(45,212,191,0.38), rgba(7,19,38,0.6), rgba(56,189,248,0.28));
  box-shadow:0 24px 60px rgba(0,0,0,0.55);
  transition:transform .4s var(--ease), box-shadow .4s;
}
.photo-card:hover{
  transform:translateY(-6px) scale(1.015);
  box-shadow:0 30px 70px rgba(0,0,0,0.65), 0 0 36px rgba(45,212,191,0.22);
}
.photo-inner{
  position:relative;border-radius:18px;overflow:hidden;
  aspect-ratio:4/5;background:linear-gradient(160deg,#081426,#040812);
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  text-align:center;padding:24px;
}
.photo-inner img{
  position:absolute;inset:0;width:100%;height:100%;object-fit:cover;
  transition:transform .6s var(--ease);
}
.photo-card:hover .photo-inner img{transform:scale(1.04)}
.photo-placeholder{
  display:flex;flex-direction:column;align-items:center;gap:12px;
  color:var(--text-muted);max-width:240px;
}
.photo-icon{
  width:64px;height:64px;border-radius:50%;
  border:2px dashed var(--border-strong);
  display:grid;place-items:center;color:var(--teal-bright);
  font-size:1.5rem;font-weight:300;
}
.photo-placeholder strong{
  font-family:'Space Grotesk',sans-serif;color:#fff;font-size:0.95rem;
  letter-spacing:0.06em;text-transform:uppercase;
}
.photo-placeholder small{font-size:0.8rem;line-height:1.5;color:var(--text-muted)}
.photo-actions{
  margin-top:14px;display:flex;justify-content:center;gap:10px;
}

/* ===== CONTACT CHIPS ===== */
.row{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.chip{
  border:1px solid var(--border-subtle);border-radius:999px;padding:4px;
  display:flex;background:rgba(7,19,38,0.65);backdrop-filter:blur(8px);
}
.chip button{
  font-family:'Space Grotesk',sans-serif;font-size:0.82rem;font-weight:600;
  letter-spacing:0.06em;text-transform:uppercase;color:#e2e8f0;
  background:none;border:0;border-radius:999px;padding:8px 16px;cursor:pointer;
  transition:background .2s, color .2s;
}
.chip button:hover{color:#fff;background:rgba(45,212,191,0.18)}
.chip .split{display:none;gap:4px}
.chip.open>.main{display:none}
.chip.open .split{display:flex}

/* ===== REFRESH STATUS FOOTER ===== */
.status-bar{
  max-width:1180px;margin:0 auto;padding:28px 28px 60px;
  border-top:1px solid rgba(255,255,255,0.06);
  display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;
  gap:12px;font-size:0.8rem;color:var(--text-muted);
}
.status-pill{
  display:inline-flex;align-items:center;gap:8px;
  padding:6px 14px;border-radius:999px;
  background:rgba(10,20,38,0.7);border:1px solid var(--border-subtle);
}
.status-dot{
  width:7px;height:7px;border-radius:50%;background:var(--teal-bright);
  box-shadow:0 0 8px var(--teal-bright);
}
.status-dot.err{background:#f87171;box-shadow:0 0 8px #f87171}

/* ===== REVEAL ANIMATIONS ===== */
.reveal{
  opacity:0;transform:translateY(28px);
  transition:opacity 0.75s var(--ease), transform 0.75s var(--ease);
}
.reveal.in{opacity:1;transform:translateY(0)}
#msg{
  position:fixed;bottom:28px;left:50%;transform:translateX(-50%);
  background:linear-gradient(120deg, var(--teal), var(--cyan));
  color:#030712;font-weight:700;font-size:0.86rem;
  padding:10px 22px;border-radius:999px;z-index:120;display:none;
  box-shadow:0 12px 30px rgba(0,0,0,0.5);
}

/* ===== RESPONSIVE ===== */
@media (max-width:900px){
  .about-grid,.grid-2{grid-template-columns:1fr}
  .social-rail{display:none}
  section{padding:96px 20px 60px}
  .nav{border-radius:20px;padding:12px 16px}
  #q{width:100%;margin-top:6px}
}
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  .orb,.reveal,.bg-layer,.card,.photo-card,.btn{animation:none!important;transition:none!important}
  .reveal{opacity:1;transform:none}
}
</style>
</head>
<body>

<div class="bg-stage" aria-hidden="true">
  <div class="bg-layer" data-depth="0.03"><div class="orb orb-1"></div></div>
  <div class="bg-layer" data-depth="0.05"><div class="orb orb-2"></div></div>
  <div class="bg-layer" data-depth="0.08"><div class="orb orb-3"></div></div>
  <div class="bg-layer" data-depth="0.02"><div class="bg-grid"></div></div>
</div>
<canvas id="bg-canvas" aria-hidden="true"></canvas>
<div class="cursor-glow" id="cursor-glow" aria-hidden="true"></div>

<div class="nav-wrap">
  <nav class="nav" aria-label="Primary Navigation">
    <a class="brand" href="#home"><span class="brand-dot"></span><span class="sig"></span></a>
    <div class="tabs"></div>
    <input id="q" list="secs" placeholder="Search  Ctrl+K" aria-label="Search sections">
    <datalist id="secs"></datalist>
  </nav>
</div>

<aside class="social-rail" aria-label="Social Links">
  <a class="ext" data-k="github" title="GitHub">&lt;/&gt;</a>
  <a class="ext" data-k="linkedin" title="LinkedIn">in</a>
  <a class="ext" data-k="x" title="X">X</a>
  <a class="ext" data-k="gmail" title="Gmail">@</a>
</aside>

<main>
  <section id="home" class="hero">
    <div class="eyebrow reveal">Digital Portfolio &amp; Analytics Lab</div>
    <h1 class="hero-title reveal" id="hero-name"></h1>
    <p class="hero-sub reveal" id="hero-sub"></p>
    <div class="hero-cta reveal">
      <a class="btn btn-primary" href="#projects">Explore Projects</a>
      <a class="btn btn-ghost" href="#about">About &amp; Contact</a>
    </div>
  </section>

  <section id="blog">
    <div class="section-head reveal">
      <div class="section-kicker">Articles &amp; Notes</div>
      <h2 class="section-title">Blog</h2>
    </div>
    <div class="card reveal"><div class="pre" data-t="blog"></div></div>
  </section>

  <section id="talks">
    <div class="section-head reveal">
      <div class="section-kicker">Presentations</div>
      <h2 class="section-title">Talks</h2>
    </div>
    <div class="card reveal"><div class="pre" data-t="talks"></div></div>
  </section>

  <section id="projects">
    <div class="section-head reveal">
      <div class="section-kicker">Selected Work</div>
      <h2 class="section-title">Projects</h2>
    </div>
    <div class="card reveal"><div class="pre" data-t="projects"></div></div>
  </section>

  <section id="education">
    <div class="section-head reveal">
      <div class="section-kicker">Credentials</div>
      <h2 class="section-title">Education</h2>
    </div>
    <div class="grid-2">
      <div class="card reveal">
        <div class="edu-role">MBA, Business Analytics &amp; Marketing</div>
        <div class="edu-meta">Shri Ramswaroop Memorial University &bull; 2023–2025 &bull; CGPA 7.5</div>
      </div>
      <div class="card reveal">
        <div class="edu-role">BBA, HR &amp; Finance</div>
        <div class="edu-meta">Dr. Shakuntala Misra National University &bull; 2019–2022 &bull; CGPA 6.5</div>
      </div>
      <div class="card reveal">
        <div class="edu-role">PCM (Higher Secondary)</div>
        <div class="edu-meta">Lucknow Model Public Inter College</div>
      </div>
      <div class="card reveal">
        <div class="edu-role">IBM Certified Business Analyst</div>
        <div class="edu-meta">April 2025</div>
      </div>
    </div>
  </section>

  <section id="about">
    <div class="section-head reveal">
      <div class="section-kicker">Profile &amp; Connect</div>
      <h2 class="section-title name"></h2>
    </div>
    <div class="about-grid">
      <div class="card reveal">
        <div class="pre" data-t="about"></div>
        <div class="row chips"></div>
      </div>
      <div class="reveal">
        <div class="photo-card">
          <div class="photo-inner" id="photo-box">
            <img id="photo" alt="Personal portrait" hidden>
            <div class="photo-placeholder" id="photo-placeholder">
              <div class="photo-icon">+</div>
              <strong>Your Photo Here</strong>
              <small>Place <code>photo.jpg</code> beside <code>app.py</code> or click below to preview a local photo.</small>
            </div>
          </div>
        </div>
        <div class="photo-actions">
          <button class="btn btn-ghost" id="pho-btn" type="button">Upload Photo Preview</button>
          <input type="file" id="file" accept="image/*" hidden>
        </div>
      </div>
    </div>
  </section>
</main>

<footer class="status-bar">
  <div class="status-pill">
    <span class="status-dot" id="status-dot"></span>
    <span id="status-text">Last updated: —</span>
  </div>
  <div id="refresh-note">Auto-refresh every 2 hours (keep app open for live updates)</div>
</footer>

<div id="msg" role="status" aria-live="polite"></div>

<script>
(() => {
  const C = __CFG__;
  const $ = s => document.querySelector(s);
  const $$ = s => [...document.querySelectorAll(s)];
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isTouch = matchMedia('(pointer: coarse)').matches;

  // Populate content
  $('.sig').textContent = C.name;
  $('#hero-name').textContent = C.name;
  $('#hero-sub').textContent = C.hero_subtitle || C.tagline || '';
  $('.name').textContent = C.name;
  $$('[data-t]').forEach(el => { el.textContent = C.text[el.dataset.t] || ''; });

  // Refresh status display
  const dot = $('#status-dot');
  const statusText = $('#status-text');
  const refreshNote = $('#refresh-note');
  if (C.refresh) {
    const mins = C.refresh.interval_minutes || 120;
    statusText.textContent = `Last updated: ${C.refresh.last_updated || 'N/A'}`;
    refreshNote.textContent = `Auto-refresh interval: ${mins} minutes (while application is running)`;
    if (C.refresh.status === 'error') {
      dot.classList.add('err');
      statusText.textContent += ' (last refresh failed — showing cached data)';
    }
  }

  // Navigation & scroll spy
  const secs = ['home','blog','talks','projects','education','about'];
  const cap = s => s[0].toUpperCase() + s.slice(1);
  const go = id => { const el = $('#' + id); if (el) el.scrollIntoView({behavior:'smooth'}); };

  secs.forEach(s => {
    const a = document.createElement('a');
    a.textContent = cap(s); a.dataset.s = s; a.href = '#' + s;
    a.onclick = e => { e.preventDefault(); go(s); };
    $('.tabs').append(a);
    $('#secs').append(new Option(cap(s)));
  });

  const spy = () => {
    let cur = 'home';
    secs.forEach(s => {
      const el = $('#' + s);
      if (el && el.getBoundingClientRect().top < 240) cur = s;
    });
    if (innerHeight + scrollY >= document.body.scrollHeight - 10) cur = 'about';
    $$('.tabs a').forEach(a => a.classList.toggle('on', a.dataset.s === cur));
  };
  addEventListener('scroll', spy, {passive:true}); spy();

  $('#q').onchange = e => {
    const v = e.target.value.trim().toLowerCase();
    const s = secs.find(x => x.startsWith(v));
    if (s && v) { go(s); e.target.value = ''; }
  };
  addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault(); $('#q').focus();
    }
  });

  // Toast helper
  let tm;
  const say = t => {
    const m = $('#msg'); m.textContent = t; m.style.display = 'block';
    clearTimeout(tm); tm = setTimeout(() => m.style.display = 'none', 2200);
  };

  // Links & contact chips
  const url = k => k === 'gmail'
    ? 'https://mail.google.com/mail/?view=cm&fs=1&to=' + encodeURIComponent(C.links.gmail)
    : C.links[k];
  const openLink = k => C.links[k] ? window.open(url(k), '_blank', 'noopener') : say('Add your ' + k + ' link at the top of app.py');
  const copy = t => {
    const fallback = () => {
      const a = document.createElement('textarea'); a.value = t;
      document.body.append(a); a.select(); document.execCommand('copy'); a.remove();
    };
    navigator.clipboard ? navigator.clipboard.writeText(t).catch(fallback) : fallback();
  };

  [['gmail','Gmail'],['linkedin','LinkedIn'],['github','GitHub']].forEach(([k,n]) => {
    const d = document.createElement('div'); d.className = 'chip';
    d.innerHTML = `<button class="main" type="button">${n}</button><span class="split"><button class="c" type="button">Copy</button><button class="o" type="button">Open ${n}</button></span>`;
    const q = s => d.querySelector(s), shut = () => d.classList.remove('open');
    q('.main').onclick = () => { $$('.chip').forEach(c => c.classList.remove('open')); d.classList.add('open'); };
    q('.c').onclick = () => {
      if (C.links[k]) { copy(C.links[k]); say(n + ' copied'); }
      else say('Add your ' + k + ' link at the top of app.py');
      shut();
    };
    q('.o').onclick = () => { openLink(k); shut(); };
    $('.chips').append(d);
  });
  $$('.ext').forEach(a => {
    a.href = '#'; a.onclick = e => { e.preventDefault(); openLink(a.dataset.k); };
  });

  // Personal Photo Placeholder & Preview
  const photoImg = $('#photo'), placeholder = $('#photo-placeholder'), fileInput = $('#file');
  const setPhoto = src => {
    if (src) {
      photoImg.src = src; photoImg.hidden = false; placeholder.style.display = 'none';
      $('#pho-btn').textContent = 'Change Photo Preview';
    } else {
      photoImg.hidden = true; placeholder.style.display = 'flex';
    }
  };
  if (C.photo) setPhoto(C.photo);
  $('#pho-btn').onclick = () => fileInput.click();
  fileInput.onchange = e => {
    const f = e.target.files[0];
    if (f) setPhoto(URL.createObjectURL(f));
  };

  // Scroll-triggered reveals
  const io = new IntersectionObserver(entries => {
    entries.forEach((en, idx) => {
      if (en.isIntersecting) {
        en.target.style.transitionDelay = `${Math.min(idx * 60, 240)}ms`;
        en.target.classList.add('in');
        io.unobserve(en.target);
      }
    });
  }, {threshold:0.12});
  $$('.reveal').forEach(el => io.observe(el));

  // Interactive Parallax Background (Cursor + Scroll)
  const layers = $$('.bg-layer');
  const glow = $('#cursor-glow');
  let tx = 0, ty = 0, cx = 0, cy = 0, sy = 0;

  if (!reducedMotion && !isTouch) {
    addEventListener('pointermove', e => {
      tx = (e.clientX / innerWidth - 0.5) * 2;
      ty = (e.clientY / innerHeight - 0.5) * 2;
      glow.style.opacity = '1';
      glow.style.left = e.clientX + 'px';
      glow.style.top = e.clientY + 'px';
    }, {passive:true});
    addEventListener('pointerleave', () => { glow.style.opacity = '0'; });
  }
  addEventListener('scroll', () => { sy = scrollY; }, {passive:true});

  // Floating subtle teal particles canvas
  const cv = $('#bg-canvas'), ctx = cv.getContext('2d');
  let W = 0, H = 0;
  const resize = () => {
    const dpr = Math.min(devicePixelRatio || 1, 1.5);
    W = innerWidth; H = innerHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  resize(); addEventListener('resize', resize);

  const count = isTouch ? 24 : 52;
  const pts = Array.from({length:count}, () => ({
    x: Math.random() * W, y: Math.random() * H,
    r: 0.8 + Math.random() * 1.8,
    vx: (Math.random() - 0.5) * 0.28,
    vy: -0.12 - Math.random() * 0.26,
    a: 0.18 + Math.random() * 0.45
  }));

  function tick() {
    if (!reducedMotion) {
      cx += (tx - cx) * 0.06;
      cy += (ty - cy) * 0.06;
      const scrollRatio = sy / Math.max(1, document.body.scrollHeight - innerHeight);
      layers.forEach(l => {
        const d = parseFloat(l.dataset.depth || '0.04');
        const mx = -cx * d * 90;
        const my = -cy * d * 70 - scrollRatio * d * 260;
        const sc = 1 + scrollRatio * d * 0.4;
        l.style.transform = `translate3d(${mx.toFixed(1)}px, ${my.toFixed(1)}px, 0) scale(${sc.toFixed(3)})`;
      });

      ctx.clearRect(0, 0, W, H);
      for (const p of pts) {
        p.x += p.vx; p.y += p.vy;
        if (p.y < -10) { p.y = H + 10; p.x = Math.random() * W; }
        if (p.x < -10) p.x = W + 10;
        if (p.x > W + 10) p.x = -10;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(45,212,191,${p.a})`;
        ctx.fill();
      }
      requestAnimationFrame(tick);
    }
  }
  tick();

  // Client-side 2-hour auto-refresh notification/reload while tab remains open
  if (C.refresh && C.refresh.interval_ms > 0) {
    setTimeout(() => {
      try { window.parent.location.reload(); } catch (_) { location.reload(); }
    }, C.refresh.interval_ms);
  }
})();
</script>
</body>
</html>
"""

DOC = HTML.replace(
    "__CFG__",
    json.dumps(cfg_payload).replace("</", "<\\/"),
)

st.html(
    "<style>"
    "header,footer,[data-testid=stToolbar],[data-testid=stDecoration]{display:none!important}"
    ".stApp{background:#03060c}"
    "iframe{position:fixed!important;top:0;left:0;width:100vw!important;height:100dvh!important;border:0;z-index:999}"
    "</style>"
)

if hasattr(st, "iframe"):
    st.iframe(DOC, height=800)
else:
    import streamlit.components.v1 as components
    components.html(DOC, height=800, scrolling=True)
