"""
style.py
Design tokens + CSS injection for Cosmic Guidance.

Palette
  --midnight     #0F1030   deepest background
  --indigo       #1A1B4B   primary panel background
  --charcoal     #211F2E   card surface
  --gold         #C9A227   primary accent (antique gold, not neon)
  --gold-soft    #E9D9A6   hover / highlight gold
  --ivory        #F4F0E6   primary text on dark
  --violet-muted #8B7FB8   secondary accent, dividers, captions

Type
  Display : 'Cormorant Garamond' (serif) — headings, the astrologer's voice
  Body    : 'Manrope' (sans) — form labels, body copy, readable at small sizes
  Eyebrow : Manrope, small caps, letter-spaced — step labels / section tags

Signature element
  A thin-line zodiac wheel, rendered as inline SVG, used once as a large
  slow-rotating watermark behind the hero, and once, small and static, as a
  divider glyph between form sections. It is the one recurring motif; every
  other surface stays quiet and disciplined around it.
"""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap');

:root {
    --midnight: #0F1030;
    --indigo: #1A1B4B;
    --charcoal: #211F2E;
    --gold: #C9A227;
    --gold-soft: #E9D9A6;
    --ivory: #F4F0E6;
    --violet-muted: #8B7FB8;
}

/* ---------- base canvas ---------- */
.stApp {
    background: radial-gradient(circle at 50% -10%, var(--indigo) 0%, var(--midnight) 65%);
    color: var(--ivory);
    font-family: 'Manrope', sans-serif;
}

section.main > div.block-container {
    max-width: 720px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}

h1, h2, h3, .cg-display {
    font-family: 'Cormorant Garamond', serif;
    color: var(--ivory);
    font-weight: 600;
    letter-spacing: 0.01em;
}

/* ---------- hero ---------- */
.cg-hero {
    position: relative;
    text-align: center;
    padding: 2.75rem 1rem 2.25rem 1rem;
    margin-bottom: 1.75rem;
    overflow: hidden;
}

.cg-hero-wheel {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 480px;
    height: 480px;
    transform: translate(-50%, -50%);
    opacity: 0.10;
    animation: cg-rotate 180s linear infinite;
    z-index: 0;
    pointer-events: none;
}

@keyframes cg-rotate {
    from { transform: translate(-50%, -50%) rotate(0deg); }
    to   { transform: translate(-50%, -50%) rotate(360deg); }
}

@media (prefers-reduced-motion: reduce) {
    .cg-hero-wheel { animation: none; }
}

.cg-eyebrow {
    position: relative;
    z-index: 1;
    font-family: 'Manrope', sans-serif;
    font-size: 0.72rem;
    letter-spacing: 0.28em;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 0.6rem;
}

.cg-hero h1 {
    position: relative;
    z-index: 1;
    font-size: 2.6rem;
    margin: 0 0 0.5rem 0;
    background: linear-gradient(90deg, var(--gold-soft), var(--gold) 60%, var(--gold-soft));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.cg-hero p {
    position: relative;
    z-index: 1;
    font-size: 1.02rem;
    color: var(--violet-muted);
    max-width: 480px;
    margin: 0 auto;
    line-height: 1.6;
}

/* ---------- section divider (signature glyph, small + static) ---------- */
.cg-divider {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
    margin: 2.4rem 0 1.4rem 0;
    color: var(--violet-muted);
}

.cg-divider .line {
    height: 1px;
    width: 64px;
    background: linear-gradient(90deg, transparent, var(--gold), transparent);
}

.cg-step-eyebrow {
    font-family: 'Manrope', sans-serif;
    font-size: 0.68rem;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: var(--gold);
}

.cg-step-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.5rem;
    color: var(--ivory);
    margin-top: 0.15rem;
}

.cg-step-sub {
    font-size: 0.88rem;
    color: var(--violet-muted);
    margin-top: 0.15rem;
    line-height: 1.5;
}

/* ---------- card wrapper for the form ---------- */
div[data-testid="stForm"] {
    background: linear-gradient(180deg, rgba(33,31,46,0.92), rgba(26,27,75,0.85));
    border: 1px solid rgba(201,162,39,0.25);
    border-radius: 18px;
    padding: 2rem 1.75rem 1.5rem 1.75rem;
    box-shadow: 0 20px 60px rgba(0,0,0,0.35);
}

/* ---------- inputs ---------- */
.stTextInput input,
.stTextArea textarea,
.stDateInput input,
.stTimeInput input,
div[data-baseweb="select"] > div {
    background-color: rgba(15,16,48,0.65) !important;
    border: 1px solid rgba(201,162,39,0.3) !important;
    border-radius: 10px !important;
    color: var(--ivory) !important;
    font-family: 'Manrope', sans-serif !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus,
.stDateInput input:focus,
.stTimeInput input:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 1px var(--gold) !important;
}

label, .stTextInput label, .stTextArea label, .stDateInput label,
.stTimeInput label, .stSelectbox label, .stRadio label {
    font-family: 'Manrope', sans-serif !important;
    font-size: 0.82rem !important;
    letter-spacing: 0.03em;
    color: var(--violet-muted) !important;
    font-weight: 600 !important;
}

/* radio pills for consultation type */
div[role="radiogroup"] {
    gap: 0.5rem;
}

div[role="radiogroup"] label {
    background: rgba(15,16,48,0.5);
    border: 1px solid rgba(201,162,39,0.25);
    border-radius: 999px;
    padding: 0.35rem 1rem !important;
    color: var(--ivory) !important;
}

/* ---------- buttons ---------- */
.stButton > button,
.stFormSubmitButton > button {
    width: 100%;
    background: linear-gradient(90deg, var(--gold) 0%, #B8901F 100%);
    color: var(--midnight);
    font-family: 'Manrope', sans-serif;
    font-weight: 700;
    letter-spacing: 0.03em;
    border: none;
    border-radius: 999px;
    padding: 0.75rem 1.5rem;
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 24px rgba(201,162,39,0.35);
    color: var(--midnight);
}

/* ---------- confirmation / alerts ---------- */
div[data-testid="stAlert"] {
    background: rgba(201,162,39,0.10);
    border: 1px solid rgba(201,162,39,0.35);
    border-radius: 12px;
    color: var(--ivory);
}

/* ---------- footer note ---------- */
.cg-footer {
    text-align: center;
    color: var(--violet-muted);
    font-size: 0.78rem;
    margin-top: 2.5rem;
    letter-spacing: 0.03em;
}

/* ---------- mobile ---------- */
@media (max-width: 640px) {
    .cg-hero h1 { font-size: 2.05rem; }
    .cg-hero-wheel { width: 320px; height: 320px; }
    div[data-testid="stForm"] { padding: 1.5rem 1.1rem 1.25rem 1.1rem; border-radius: 14px; }
    section.main > div.block-container { padding-left: 0.9rem; padding-right: 0.9rem; }
}

/* hide default streamlit chrome for a native-app feel */
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
</style>
"""

# Thin-line zodiac wheel, used as the hero watermark (rotates) and can be
# reused wherever the signature motif is wanted.
ZODIAC_WHEEL_SVG = """
<svg class="cg-hero-wheel" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <circle cx="100" cy="100" r="96" fill="none" stroke="#C9A227" stroke-width="0.6"/>
  <circle cx="100" cy="100" r="76" fill="none" stroke="#C9A227" stroke-width="0.6"/>
  <circle cx="100" cy="100" r="4" fill="#C9A227"/>
  <g stroke="#C9A227" stroke-width="0.5">
    <line x1="100" y1="4" x2="100" y2="196"/>
    <line x1="4" y1="100" x2="196" y2="100"/>
    <line x1="26.9" y1="26.9" x2="173.1" y2="173.1"/>
    <line x1="173.1" y1="26.9" x2="26.9" y2="173.1"/>
  </g>
  <g fill="#C9A227">
    <circle cx="100" cy="4" r="2"/>
    <circle cx="100" cy="196" r="2"/>
    <circle cx="4" cy="100" r="2"/>
    <circle cx="196" cy="100" r="2"/>
    <circle cx="26.9" cy="26.9" r="2"/>
    <circle cx="173.1" cy="173.1" r="2"/>
    <circle cx="173.1" cy="26.9" r="2"/>
    <circle cx="26.9" cy="173.1" r="2"/>
  </g>
</svg>
"""


def inject_css():
    import streamlit as st
    st.markdown(CSS, unsafe_allow_html=True)


def render_divider(step_label: str, title: str, subtitle: str):
    """Small static section divider used between form steps."""
    import streamlit as st
    st.markdown(
        f"""
        <div class="cg-divider">
            <div class="line"></div>
            <span>&#10022;</span>
            <div class="line"></div>
        </div>
        <div style="text-align:center;">
            <div class="cg-step-eyebrow">{step_label}</div>
            <div class="cg-step-title">{title}</div>
            <div class="cg-step-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
