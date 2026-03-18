"""
app.py  ─  AI Learning Roadmap Generator
Main Streamlit application entry point.

Run with:
    streamlit run app.py
"""

import streamlit as st
import os
import sys
from dotenv import load_dotenv

# ── Local imports ─────────────────────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))
from utils.prompts import SYSTEM_PROMPT, build_roadmap_prompt
from utils.ai_generator import generate_roadmap, get_active_provider, validate_api_key
from exports.exporter import export_to_pdf, export_to_txt, safe_filename

# ── Load env vars ─────────────────────────────────────────────────────────────
load_dotenv()

# ═══════════════════════════════════════════════════════════════
# Page config (must be FIRST Streamlit call)
# ═══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="AI Learning Roadmap Generator",
    page_icon="🗺️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "AI Learning Roadmap Generator — powered by OpenAI / Gemini",
    },
)

# ═══════════════════════════════════════════════════════════════
# Custom CSS — dark editorial aesthetic
# ═══════════════════════════════════════════════════════════════
st.markdown("""
<style>
/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,300;0,400;1,300&family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;1,9..40,300&display=swap');

/* ── Root variables ── */
:root {
    --bg:          #0d0f14;
    --surface:     #13161e;
    --surface2:    #1a1e28;
    --border:      #252a38;
    --accent:      #4f8ef7;
    --accent2:     #a78bfa;
    --gold:        #f0c040;
    --text:        #e8eaf0;
    --text-muted:  #7a8099;
    --success:     #34d399;
    --danger:      #f87171;
    --radius:      12px;
}

/* ── Global reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}

/* ── Hide Streamlit branding ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3rem 1rem 2rem;
    position: relative;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    color: white;
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    padding: 4px 14px;
    border-radius: 20px;
    margin-bottom: 1.2rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif !important;
    font-weight: 800 !important;
    font-size: clamp(2rem, 5vw, 3.2rem) !important;
    color: var(--text) !important;
    line-height: 1.1 !important;
    margin: 0 !important;
}
.hero h1 span {
    background: linear-gradient(135deg, var(--accent) 0%, var(--accent2) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-sub {
    color: var(--text-muted);
    font-size: 1rem;
    margin-top: 0.8rem;
    font-weight: 300;
}

/* ── Cards ── */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.5rem;
    margin-bottom: 1rem;
}
.card-accent {
    border-left: 3px solid var(--accent);
}
.stat-row {
    display: flex;
    gap: 1rem;
    margin: 1.2rem 0;
}
.stat {
    flex: 1;
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.8rem 1rem;
    text-align: center;
}
.stat-number {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    color: var(--accent);
}
.stat-label {
    font-size: 0.72rem;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 2px;
}

/* ── Roadmap output area ── */
.roadmap-container {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 2rem;
    line-height: 1.8;
}
.roadmap-container h2 {
    font-family: 'Syne', sans-serif !important;
    font-size: 1.3rem !important;
    color: var(--accent) !important;
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.4rem;
    margin-top: 1.8rem !important;
}
.roadmap-container h3 {
    font-family: 'Syne', sans-serif !important;
    font-size: 1.05rem !important;
    color: var(--gold) !important;
    margin-top: 1.2rem !important;
}
.roadmap-container strong {
    color: var(--text) !important;
}
.roadmap-container code {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 1px 6px;
    font-family: 'DM Mono', monospace;
    font-size: 0.88em;
    color: var(--accent2);
}
.roadmap-container hr {
    border: none;
    border-top: 1px solid var(--border);
    margin: 1.5rem 0;
}
.roadmap-container ul, .roadmap-container ol {
    padding-left: 1.4rem;
}
.roadmap-container li {
    margin-bottom: 0.3rem;
    color: #c8ccd8;
}
.roadmap-container a {
    color: var(--accent) !important;
    text-decoration: none;
}
.roadmap-container a:hover {
    text-decoration: underline;
}

/* ── Streamlit input overrides ── */
[data-testid="stTextInput"] input,
[data-testid="stSelectbox"] > div > div {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(79, 142, 247, 0.2) !important;
}

/* ── Buttons ── */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: 0.03em !important;
    padding: 0.6rem 1.8rem !important;
    transition: opacity 0.2s, transform 0.1s !important;
    width: 100% !important;
}
[data-testid="stButton"] > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}
[data-testid="stButton"] > button:active {
    transform: translateY(0) !important;
}

/* ── Download buttons ── */
[data-testid="stDownloadButton"] > button {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important;
    width: 100% !important;
    transition: border-color 0.2s !important;
}
[data-testid="stDownloadButton"] > button:hover {
    border-color: var(--accent) !important;
    color: var(--accent) !important;
}

/* ── Alerts / info boxes ── */
[data-testid="stAlert"] {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
}

/* ── Sidebar labels ── */
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stMarkdown {
    color: var(--text) !important;
}
[data-testid="stSidebar"] h2, 
[data-testid="stSidebar"] h3 {
    font-family: 'Syne', sans-serif !important;
    color: var(--text) !important;
}

/* ── Mono label ── */
.mono-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 0.4rem;
    display: block;
}

/* ── Provider badge ── */
.provider-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 3px 12px;
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: var(--text-muted);
}
.provider-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: var(--success);
    display: inline-block;
}

/* ── Progress bar ── */
.stProgress > div > div > div {
    background: linear-gradient(90deg, var(--accent), var(--accent2)) !important;
}

/* ── Spinner ── */
.stSpinner > div { border-top-color: var(--accent) !important; }

/* ── Export section ── */
.export-title {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 0.8rem;
}

/* ── Tip box ── */
.tip-box {
    background: linear-gradient(135deg, rgba(79,142,247,0.08), rgba(167,139,250,0.08));
    border: 1px solid rgba(79,142,247,0.25);
    border-radius: 8px;
    padding: 0.9rem 1.1rem;
    font-size: 0.88rem;
    color: var(--text-muted);
    margin-top: 1rem;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--accent); }
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# Session state initialisation
# ═══════════════════════════════════════════════════════════════
if "roadmap_text" not in st.session_state:
    st.session_state.roadmap_text = ""
if "skill_name" not in st.session_state:
    st.session_state.skill_name = ""
if "generating" not in st.session_state:
    st.session_state.generating = False


# ═══════════════════════════════════════════════════════════════
# Sidebar
# ═══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    st.markdown("---")

    # API key status
    is_valid, key_msg = validate_api_key()
    provider = get_active_provider()
    if is_valid:
        st.markdown(
            f'<div class="provider-badge"><span class="provider-dot"></span>'
            f'{provider} connected</div>',
            unsafe_allow_html=True,
        )
    else:
        st.error(f"🔑 {key_msg}")

    st.markdown("<br>", unsafe_allow_html=True)

    # Experience level
    st.markdown('<span class="mono-label">Experience Level</span>', unsafe_allow_html=True)
    experience_level = st.selectbox(
        label="Experience Level",
        options=["Beginner", "Intermediate", "Advanced"],
        index=0,
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # LangChain toggle
    st.markdown('<span class="mono-label">Prompt Orchestration</span>', unsafe_allow_html=True)
    use_langchain = st.toggle("Use LangChain", value=False, help="Routes generation through LangChain. Falls back to direct API if not installed.")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("---")

    # Quick-fill examples
    st.markdown("### 💡 Try These Skills")
    example_skills = [
        "Python Programming",
        "Data Science",
        "Machine Learning",
        "AI Automation",
        "Web Development",
        "LLM Engineering",
        "DevOps & CI/CD",
        "Cloud Architecture",
    ]
    for ex in example_skills:
        if st.button(ex, key=f"ex_{ex}"):
            st.session_state["prefill_skill"] = ex

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("---")

    # About
    st.markdown("""
    <div style="font-size:0.78rem; color:#7a8099; line-height:1.6;">
    <strong style="color:#e8eaf0;">AI Roadmap Generator</strong><br>
    Powered by Groq / OpenAI / Gemini<br><br>
    Enter any skill → get a personalised 30-day plan with daily tasks, resources, and a final project.
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# Main area
# ═══════════════════════════════════════════════════════════════

# Hero header
st.markdown("""
<div class="hero">
    <div class="hero-badge">✦ AI-Powered Learning</div>
    <h1>Your Personal <span>Learning Roadmap</span><br>Generator</h1>
    <p class="hero-sub">Enter any skill. Get a structured 30-day learning plan — daily topics, tasks & projects.</p>
</div>
""", unsafe_allow_html=True)

# Stats strip
st.markdown("""
<div class="stat-row">
    <div class="stat">
        <div class="stat-number">30</div>
        <div class="stat-label">Days Planned</div>
    </div>
    <div class="stat">
        <div class="stat-number">4</div>
        <div class="stat-label">Weekly Phases</div>
    </div>
    <div class="stat">
        <div class="stat-number">∞</div>
        <div class="stat-label">Skills Supported</div>
    </div>
    <div class="stat">
        <div class="stat-number">1</div>
        <div class="stat-label">Final Project</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Input section ─────────────────────────────────────────────────────────────
col_input, col_btn = st.columns([4, 1], gap="small")

# Pre-fill from sidebar example click
prefill = st.session_state.pop("prefill_skill", "")

with col_input:
    st.markdown('<span class="mono-label">What do you want to learn?</span>', unsafe_allow_html=True)
    skill_input = st.text_input(
        label="Skill",
        value=prefill,
        placeholder="e.g. Python, Data Science, AI Automation, Web3...",
        label_visibility="collapsed",
    )

with col_btn:
    st.markdown('<span class="mono-label">&nbsp;</span>', unsafe_allow_html=True)
    generate_clicked = st.button("🗺️ Generate Roadmap", type="primary", use_container_width=True)

# Tip
st.markdown("""
<div class="tip-box">
    💡 <strong>Tip:</strong> Be specific for better results — try <em>"Prompt Engineering for LLMs"</em> instead of just <em>"AI"</em>.
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── helper ──────────────────────────────────────────────────────────────────
def _md_to_safe(text: str) -> str:
    return text


# ═══════════════════════════════════════════════════════════════
# Generation logic
# ═══════════════════════════════════════════════════════════════
if generate_clicked:
    skill_name = skill_input.strip()

    if not skill_name:
        st.warning("⚠️  Please enter a skill name before generating.")
    elif not is_valid:
        st.error(f"🔑 {key_msg}")
    else:
        st.session_state.skill_name = skill_name
        st.session_state.roadmap_text = ""

        # Build prompts
        system_prompt = SYSTEM_PROMPT
        user_prompt   = build_roadmap_prompt(skill_name, experience_level)

        st.markdown("---")
        st.markdown(f"### 🗺️ 30-Day Roadmap: **{skill_name}**")
        st.markdown(f"*Level: {experience_level} · Provider: {provider}*")
        st.markdown("<br>", unsafe_allow_html=True)

        # Progress bar + streaming output
        progress_bar = st.progress(0, text="Initialising AI generator...")
        roadmap_placeholder = st.empty()

        full_text = ""
        chunk_count = 0

        try:
            for chunk in generate_roadmap(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                stream=(not use_langchain),
                use_langchain=use_langchain,
            ):
                full_text += chunk
                chunk_count += 1

                # Update progress heuristically
                progress = min(0.95, chunk_count / 150)
                progress_bar.progress(progress, text="Generating your personalised roadmap...")

                # Render markdown live inside styled container
                roadmap_placeholder.markdown(full_text)

            progress_bar.progress(1.0, text="✅ Roadmap complete!")
            st.session_state.roadmap_text = full_text

            # Final clean render
            roadmap_placeholder.markdown(full_text)
            st.success("🎉 Your 30-day roadmap is ready! Scroll down to export it.")

        except Exception as e:
            progress_bar.empty()
            st.error(f"❌ Generation failed: {str(e)}")
            st.info("Check your API key in the .env file and try again.")


# ═══════════════════════════════════════════════════════════════
# Show previously generated roadmap (persisted in session)
# ═══════════════════════════════════════════════════════════════
if st.session_state.roadmap_text and not generate_clicked:
    st.markdown("---")
    st.markdown(f"### 🗺️ 30-Day Roadmap: **{st.session_state.skill_name}**")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(st.session_state.roadmap_text)


# ═══════════════════════════════════════════════════════════════
# Export section (shown once roadmap exists)
# ═══════════════════════════════════════════════════════════════
if st.session_state.roadmap_text:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown('<p class="export-title">▣ Export your roadmap</p>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3, gap="small")

    # ── PDF export ────────────────────────────────────────────
    with col1:
        try:
            pdf_bytes = export_to_pdf(
                st.session_state.roadmap_text,
                st.session_state.skill_name,
            )
            st.download_button(
                label="📄 Download as PDF",
                data=pdf_bytes,
                file_name=safe_filename(st.session_state.skill_name, "pdf"),
                mime="application/pdf",
                use_container_width=True,
            )
        except Exception as e:
            st.warning(f"PDF export failed: {e}. Install fpdf2 with `pip install fpdf2`.")

    # ── TXT export ────────────────────────────────────────────
    with col2:
        txt_bytes = export_to_txt(
            st.session_state.roadmap_text,
            st.session_state.skill_name,
        )
        st.download_button(
            label="📝 Download as TXT",
            data=txt_bytes,
            file_name=safe_filename(st.session_state.skill_name, "txt"),
            mime="text/plain",
            use_container_width=True,
        )

    # ── Copy / Markdown download ──────────────────────────────
    with col3:
        # Reliable alternative: download as Markdown (opens in any text editor)
        md_bytes = st.session_state.roadmap_text.encode("utf-8")
        st.download_button(
            label="📋 Download as Markdown",
            data=md_bytes,
            file_name=safe_filename(st.session_state.skill_name, "md"),
            mime="text/markdown",
            use_container_width=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Reset button
    if st.button("🔄 Generate a New Roadmap", use_container_width=False):
        st.session_state.roadmap_text = ""
        st.session_state.skill_name = ""
        st.rerun()
