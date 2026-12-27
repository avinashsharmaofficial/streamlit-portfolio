import streamlit as st

st.set_page_config(
    page_title="Avinash Sharma — Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# Custom CSS — Replicating the dark canvas + cream sketchbook card UI
# -----------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=DM+Serif+Display&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --bg-dark: #1A1A1A;
    --cream: #FBF3E4;
    --cream-alt: #F4E9D6;
    --red: #D84B37;
    --red-dark: #B53826;
    --ink: #241F1C;
    --muted: #6C625B;
    --grid-line: rgba(216, 75, 55, 0.14);
}

/* Hide Streamlit chrome */
#MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"] {
    display: none !important;
    visibility: hidden !important;
}

.stApp {
    background-color: var(--bg-dark);
    color: var(--cream);
    font-family: 'Inter', sans-serif;
}

/* Side vertical terracotta stamp borders (matching video edges) */
.stApp::before,
.stApp::after {
    content: "";
    position: fixed;
    top: 0;
    bottom: 0;
    width: 34px;
    z-index: 50;
    background-color: var(--red);
    background-image:
        repeating-linear-gradient(
            180deg,
            transparent 0px,
            transparent 26px,
            rgba(251, 243, 228, 0.25) 26px,
            rgba(251, 243, 228, 0.25) 28px,
            transparent 28px,
            transparent 54px
        );
    border-color: rgba(251, 243, 228, 0.35);
    pointer-events: none;
}
.stApp::before { left: 0; border-right: 2px dashed rgba(251, 243, 228, 0.4); }
.stApp::after  { right: 0; border-left: 2px dashed rgba(251, 243, 228, 0.4); }

/* Main container width */
.block-container {
    max-width: 980px !important;
    padding: 1.5rem 2.5rem 4rem 2.5rem !important;
    margin: 0 auto !important;
}

/* Top Nav */
.top-nav {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 2.2rem;
    padding: 1rem 0 2rem 0;
    font-family: 'Caveat', cursive;
    font-size: 1.55rem;
    letter-spacing: 0.5px;
}
.top-nav a {
    color: var(--cream);
    text-decoration: none;
    transition: color 0.2s ease;
}
.top-nav a:hover {
    color: var(--red);
    text-decoration: underline wavy var(--red);
}

/* Cream Sketchbook Hero Card */
.hero-card {
    background-color: var(--cream);
    background-image:
        linear-gradient(var(--grid-line) 1px, transparent 1px),
        linear-gradient(90deg, var(--grid-line) 1px, transparent 1px);
    background-size: 24px 24px;
    border: 4px solid var(--red);
    border-radius: 26px;
    padding: 3rem 2.8rem;
    color: var(--ink);
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45);
    position: relative;
    margin-bottom: 2.5rem;
}
.name-badge {
    font-family: 'Caveat', cursive;
    font-size: 2rem;
    font-weight: 700;
    color: var(--ink);
    margin-bottom: 0.2rem;
}
.role-subtitle {
    font-family: 'Inter', sans-serif;
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--muted);
    margin-bottom: 1rem;
}
.hero-headline {
    font-family: 'DM Serif Display', serif;
    font-size: 3.1rem;
    line-height: 1.1;
    color: var(--red);
    margin: 0.4rem 0 1.2rem 0;
}
.hero-headline span.highlight {
    font-style: italic;
    border-bottom: 4px dashed var(--red);
}
.hero-meta {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    color: var(--muted);
    margin-top: 1rem;
}
.hero-summary {
    font-size: 0.96rem;
    line-height: 1.65;
    color: #3A332E;
    margin-top: 1.2rem;
    max-width: 92%;
}
.hero-stats {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
    margin-top: 0.5rem;
}
.stat-box {
    background: #FFFFFF;
    border: 2px solid var(--red);
    border-radius: 14px;
    padding: 1rem 1.1rem;
    text-align: center;
    box-shadow: 4px 4px 0px rgba(216, 75, 55, 0.22);
}
.stat-num {
    font-family: 'DM Serif Display', serif;
    font-size: 1.9rem;
    color: var(--red);
    line-height: 1.1;
}
.stat-label {
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--ink);
    margin-top: 0.25rem;
}

/* Section Card: "3 things I strongly believe in" */
.beliefs-card {
    background-color: var(--cream);
    border: 4px solid var(--red);
    border-radius: 26px;
    padding: 2.5rem 2.2rem 3rem 2.2rem;
    color: var(--ink);
    margin-bottom: 2.8rem;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45);
    text-align: center;
}
.section-script {
    font-family: 'Caveat', cursive;
    font-size: 1.9rem;
    color: var(--red);
    margin-bottom: 1.8rem;
    text-align: left;
}
.notes-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 1.8rem;
}
.note {
    width: 245px;
    padding: 1.6rem 1.2rem;
    font-family: 'Caveat', cursive;
    font-size: 1.65rem;
    font-weight: 700;
    line-height: 1.25;
    color: var(--ink);
    box-shadow: 6px 8px 18px rgba(0, 0, 0, 0.16);
    border-radius: 4px;
    position: relative;
}
.note-lined {
    background-color: #FFFDF7;
    background-image: repeating-linear-gradient(
        transparent, transparent 25px, #9BB9D4 25px, #9BB9D4 26px
    );
    transform: rotate(-3deg);
    border-left: 3px solid #E58C7D;
}
.note-grid {
    background-color: #EAEAE6;
    background-image:
        linear-gradient(rgba(0,0,0,0.08) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,0,0,0.08) 1px, transparent 1px);
    background-size: 16px 16px;
    transform: rotate(2deg);
}
.note-kraft {
    background-color: #E3D2BA;
    transform: rotate(-1.5deg);
    border-top: 6px solid #C9B294;
}

/* Dark Cutting-Mat Work Board */
.work-board {
    background-color: #141414;
    background-image:
        linear-gradient(rgba(255,255,255,0.07) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.07) 1px, transparent 1px);
    background-size: 32px 32px;
    border: 4px solid var(--red);
    border-radius: 24px;
    padding: 2.4rem 2.2rem;
    margin-bottom: 2.8rem;
    box-shadow: 0 20px 45px rgba(0, 0, 0, 0.55);
}
.board-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.6rem;
    border-bottom: 1px dashed rgba(251, 243, 228, 0.25);
    padding-bottom: 0.7rem;
}
.board-title {
    font-family: 'Caveat', cursive;
    font-size: 2.2rem;
    color: var(--cream);
}
.board-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    color: var(--red);
    background: rgba(216, 75, 55, 0.14);
    border: 1px solid var(--red);
    padding: 0.25rem 0.7rem;
    border-radius: 999px;
}
.work-card {
    background: var(--cream);
    color: var(--ink);
    border-radius: 16px;
    padding: 1.4rem 1.5rem;
    margin-bottom: 1.2rem;
    border: 2px solid #EFE4D0;
    box-shadow: 0 8px 20px rgba(0,0,0,0.3);
    height: 100%;
}
.work-card-title {
    font-family: 'DM Serif Display', serif;
    font-size: 1.3rem;
    color: var(--ink);
    margin-bottom: 0.2rem;
}
.work-card-meta {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.76rem;
    color: var(--red);
    font-weight: 600;
    margin-bottom: 0.7rem;
}
.work-card ul {
    padding-left: 1.15rem;
    margin: 0.4rem 0 0.8rem 0;
    font-size: 0.88rem;
    line-height: 1.55;
    color: #3A332E;
}
.pill-row {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-top: 0.6rem;
}
.pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    background: #EFE4D0;
    color: var(--ink);
    padding: 0.2rem 0.55rem;
    border-radius: 6px;
    border: 1px solid rgba(36,31,28,0.12);
}

/* Ruled Index Card: "What I look for" / Connect */
.connect-card {
    background-color: var(--cream);
    border: 4px solid var(--red);
    border-radius: 22px;
    padding: 2.3rem 2.4rem;
    color: var(--ink);
    box-shadow: 0 18px 40px rgba(0,0,0,0.45);
    margin-bottom: 2.5rem;
}
.connect-title {
    font-family: 'Caveat', cursive;
    font-size: 2.1rem;
    color: var(--red);
    margin-bottom: 0.8rem;
    border-bottom: 2px solid var(--red);
    padding-bottom: 0.3rem;
}
.connect-item {
    font-family: 'Caveat', cursive;
    font-size: 1.5rem;
    color: var(--ink);
    padding: 0.55rem 0;
    border-bottom: 1px solid rgba(216, 75, 55, 0.28);
}
.cta-btn {
    display: inline-block;
    margin-top: 1.4rem;
    padding: 0.65rem 1.8rem;
    border: 2px solid var(--red);
    border-radius: 10px;
    font-family: 'Caveat', cursive;
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--red);
    text-decoration: none;
    background: transparent;
    transition: all 0.2s ease;
}
.cta-btn:hover {
    background: var(--red);
    color: var(--cream);
}
.avatar-frame {
    border: 5px solid var(--red);
    border-radius: 18px;
    height: 100%;
    min-height: 220px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background: #FFFDF7;
    padding: 1.2rem;
    text-align: center;
}
.avatar-initials {
    font-family: 'DM Serif Display', serif;
    font-size: 3.2rem;
    color: var(--red);
    line-height: 1;
}
.avatar-caption {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    color: var(--muted);
    margin-top: 0.7rem;
}

/* Footer */
.site-footer {
    text-align: center;
    padding: 1.2rem 0 2rem 0;
}
.footer-tagline {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    color: rgba(251, 243, 228, 0.65);
    margin-bottom: 0.6rem;
}
.footer-sig {
    font-family: 'Caveat', cursive;
    font-size: 2.6rem;
    font-weight: 700;
    color: var(--red);
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Top Navigation Bar
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="top-nav">
        <a href="#about">About</a>
        <a href="#work">Work</a>
        <a href="#skills">Skills</a>
        <a href="#connect">Connect</a>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Hero Card (Cream Graph Paper Sketchbook Card)
# -----------------------------------------------------------------------------
st.markdown('<div id="about"></div>', unsafe_allow_html=True)
hero_col1, hero_col2 = st.columns([1.45, 1], gap="large")

with hero_col1:
    st.markdown(
        """
        <div class="hero-card" style="margin-bottom: 0;">
            <div class="name-badge">Avinash Sharma</div>
            <div class="role-subtitle">MIS Executive · Business Reporting &amp; Data Analytics</div>
            <div class="hero-headline">
                Data should feel <span class="highlight">actionable</span>
            </div>
            <div class="hero-meta">📍 Lucknow, India &nbsp;·&nbsp; GMT +5:30 &nbsp;·&nbsp; MBA (Business Analytics &amp; Marketing)</div>
            <div class="hero-summary">
                Business Analytics post-graduate with over a year of experience in MIS reporting,
                inventory allocation, and supply chain optimization across retail and mobile
                distribution. Focused on KPI scorecards, ERP/WMS/Excel workflows, and Python
                automation tools built for team-wide adoption.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with hero_col2:
    st.markdown(
        """
        <div class="hero-card" style="padding: 1.6rem 1.4rem; margin-bottom: 0; height: 100%; display: flex; flex-direction: column; justify-content: center;">
            <div class="hero-stats">
                <div class="stat-box">
                    <div class="stat-num">23</div>
                    <div class="stat-label">Zones Managed</div>
                </div>
                <div class="stat-box">
                    <div class="stat-num">100+</div>
                    <div class="stat-label">Distributors</div>
                </div>
                <div class="stat-box">
                    <div class="stat-num">2L+</div>
                    <div class="stat-label">Rows Processed</div>
                </div>
                <div class="stat-box">
                    <div class="stat-num">20K</div>
                    <div class="stat-label">Units Repatriated</div>
                </div>
            </div>
            <div style="text-align:center; margin-top: 1.2rem; font-family: 'Caveat', cursive; font-size: 1.35rem; color: #D84B37;">
                IBM Certified Business Analyst (2025)
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<div style='height: 2.2rem;'></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# "3 things I strongly believe in" Section
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="beliefs-card">
        <div class="section-script">3 things I strongly believe in</div>
        <div class="notes-row">
            <div class="note note-lined">Audit accuracy before you automate.</div>
            <div class="note note-grid">Dashboards should drive decisions.</div>
            <div class="note note-kraft">Build SOPs teams actually adopt.</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Dark Cutting-Mat Work & Projects Board
# -----------------------------------------------------------------------------
st.markdown('<div id="work"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="work-board">
        <div class="board-header">
            <div class="board-title">Experience &amp; Featured Work</div>
            <div class="board-tag">EXPERIENCE + PROJECTS</div>
        </div>
    """,
    unsafe_allow_html=True,
)

w1, w2 = st.columns(2, gap="medium")
with w1:
    st.markdown(
        """
        <div class="work-card">
            <div class="work-card-title">Executive — Regenvo Mobile Pvt. Ltd. (Vivo-UP)</div>
            <div class="work-card-meta">Feb 2026 – Present · Lucknow (On-site)</div>
            <ul>
                <li>Managed end-to-end MIS reporting across <b>23 zones</b> (daily, weekly, monthly &amp; ad-hoc).</li>
                <li>Monitored sales, inventory, and distribution performance across <b>100+ distributors</b>.</li>
                <li>Built and maintained <b>8–10 KPI dashboards</b> and analyzed datasets with <b>2 lakh+ rows</b>.</li>
                <li>Developed Python-based reporting automation tools and reusable apps to cut manual effort.</li>
            </ul>
            <div class="pill-row">
                <span class="pill">ERP</span><span class="pill">Advanced Excel</span>
                <span class="pill">Python</span><span class="pill">Pandas</span>
                <span class="pill">CusTkinter</span><span class="pill">KPI Monitoring</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with w2:
    st.markdown(
        """
        <div class="work-card">
            <div class="work-card-title">Management Trainee — V-Bazaar Retail Pvt. Ltd.</div>
            <div class="work-card-meta">June 2025 – Feb 2026 · Gurugram (On-site)</div>
            <ul>
                <li>Governed warehouse MIS operations and tracked stock pipelines for inventory accuracy.</li>
                <li>Optimized store allocation model using historical regional sales data to boost turnover.</li>
                <li>Sole lead on a <b>20,000-unit reverse-logistics project</b>, repatriating aged stock in 20 days.</li>
                <li>Consolidated vehicle routing with return pickups to reduce transport costs.</li>
            </ul>
            <div class="pill-row">
                <span class="pill">SCM</span><span class="pill">WMS</span>
                <span class="pill">ERP</span><span class="pill">Inventory Control</span>
                <span class="pill">Stock Allocation</span><span class="pill">Python</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

p1, p2 = st.columns(2, gap="medium")
with p1:
    st.markdown(
        """
        <div class="work-card">
            <div class="work-card-title">Universal Sales Reporting &amp; Build Automation Suite</div>
            <div class="work-card-meta">Aug 2026 – Sept 2026 · Regenvo Mobile Pvt. Ltd.</div>
            <ul>
                <li>Multithreaded desktop GUI (<code>customtkinter</code>, <code>openpyxl</code>) splitting multi-sheet Excel reports by headers while preserving styles, merges, conditional formatting &amp; remapped formulas.</li>
                <li>One-click Python workflow to process 2–3 raw files and refresh dashboards without VBA.</li>
                <li>Built a drag-and-drop PyInstaller GUI compiler with live logs, icon picker &amp; config locking.</li>
            </ul>
            <div class="pill-row">
                <span class="pill">openpyxl</span><span class="pill">customtkinter</span>
                <span class="pill">threading</span><span class="pill">PyInstaller</span>
                <span class="pill">ETL</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with p2:
    st.markdown(
        """
        <div class="work-card">
            <div class="work-card-title">Summer GRT Inter-Transfer &amp; Cost Reduction</div>
            <div class="work-card-meta">Sept 2025 – Oct 2025 · V-Bazaar Retail</div>
            <ul>
                <li>Spearheaded end-to-end summer GRT optimization as sole lead, streamlining transit routes to eliminate redundant freight costs.</li>
                <li>Audited incoming seasonal shipments and standardized package sorting workflows.</li>
                <li>Aligned retail and warehouse teams to minimize inter-store transfer costs and discrepancies.</li>
            </ul>
            <div class="pill-row">
                <span class="pill">LOGIC ERP</span><span class="pill">WMS</span>
                <span class="pill">Route Optimization</span><span class="pill">Audits</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# Skills & Education Card
# -----------------------------------------------------------------------------
st.markdown('<div id="skills"></div>', unsafe_allow_html=True)
s_col1, s_col2 = st.columns([1.2, 1], gap="large")

with s_col1:
    st.markdown(
        """
        <div class="connect-card" style="height: 100%; margin-bottom: 0;">
            <div class="connect-title">Skills &amp; Toolkit</div>
            <div style="font-size: 0.9rem; line-height: 1.75;">
                <b>Tools &amp; Platforms:</b> Advanced MS Excel (Visualization &amp; Automation), PowerPoint Advanced, Power BI, Python (Pandas, Selenium, CusTkinter, OS), SQL Basics, ERP (Logic, V-Work)<br>
                <b>Automation &amp; AI:</b> Python scripting &amp; automation, Excel automation, Gen AI tools<br>
                <b>Business Skills:</b> MIS Reporting, Analytics, Inventory &amp; SCM, Process Optimization, Stakeholder Communication, UAT, Requirement Gathering<br>
                <b>Documentation:</b> BRD, FRD, SOPs, SWIs
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with s_col2:
    st.markdown(
        """
        <div class="connect-card" style="height: 100%; margin-bottom: 0;">
            <div class="connect-title">Education &amp; Certs</div>
            <div style="font-size: 0.88rem; line-height: 1.65;">
                <b>MBA — Business Analytics &amp; Marketing</b><br>
                Shri Ramswaroop Memorial University · 2023–2025 · CGPA 7.5<br><br>
                <b>BBA — HR &amp; Finance</b><br>
                Dr. Shakuntala Misra National University · 2019–2022 · CGPA 6.5<br><br>
                <b>PCM</b> · Lucknow Model Public Inter College<br>
                <b>Cert:</b> IBM Certified Business Analyst (April 2025)
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<div style='height: 2.2rem;'></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# "What I look for" & Connect Index Card (matching video outro)
# -----------------------------------------------------------------------------
st.markdown('<div id="connect"></div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="connect-card">
        <div style="display: flex; flex-wrap: wrap; gap: 2rem; align-items: stretch;">
            <div style="flex: 1.4; min-width: 260px;">
                <div class="connect-title">What I look for</div>
                <div class="connect-item">☐ &nbsp; Impactful MIS &amp; analytics work</div>
                <div class="connect-item">☐ &nbsp; Workflow &amp; Python automation</div>
                <div class="connect-item">☐ &nbsp; Collaborative, data-driven teams</div>
                <a class="cta-btn" href="mailto:avinashsharma.official3@gmail.com">Let's chat!</a>
                <a class="cta-btn" style="margin-left: 0.8rem;" href="https://www.linkedin.com" target="_blank">LinkedIn ↗</a>
            </div>
            <div style="flex: 1; min-width: 210px;">
                <div class="avatar-frame">
                    <div class="avatar-initials">AS</div>
                    <div class="avatar-caption">
                        +91 8932081535<br>
                        avinashsharma.official3@gmail.com<br>
                        Lucknow, India
                    </div>
                </div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Footer
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="site-footer">
        <div class="footer-tagline">✦ Built with Streamlit · Lucknow, Uttar Pradesh, India ✦</div>
        <div class="footer-sig">Avinash Sharma</div>
    </div>
    """,
    unsafe_allow_html=True,
)