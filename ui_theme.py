import streamlit as st
import matplotlib.pyplot as plt

BG = "#F3F6FB"
NAVY = "#172B4D"
BLUE = "#3157C8"
TEAL = "#0F8B8D"
INK = "#17243A"
MUTED = "#52627A"
GRID = "#DCE4EF"


def apply_app_style():
    st.markdown("""
    <style>
    :root { color-scheme: light; }
    .stApp { background: #F3F6FB; color: #17243A; }
    [data-testid="stHeader"] { background: rgba(243,246,251,.96); }
    [data-testid="stAppViewContainer"] .main .block-container {
        max-width: 1440px; padding-top: 2rem; padding-bottom: 3rem;
    }
    html, body, [class*="css"], [data-testid="stMarkdownContainer"] {
        font-family: "Segoe UI", Arial, sans-serif;
    }
    h1 { color:#17243A !important; font-size:2.15rem !important; font-weight:800 !important; letter-spacing:-.035em; }
    h2 { color:#203653 !important; font-size:1.55rem !important; font-weight:750 !important; }
    h3 { color:#203653 !important; font-size:1.18rem !important; font-weight:700 !important; }
    p, li { color:#43546B; font-size:1rem; line-height:1.62; }
    label, [data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] {
        color:#263B56 !important; font-size: .98rem !important; font-weight:650 !important;
    }
    [data-testid="stCaptionContainer"] p { color:#64748B !important; font-size:.88rem !important; }
    [data-testid="stSidebar"] { background:#172B4D; }
    [data-testid="stSidebar"] * { color:#F2F6FF !important; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#D6E1F2 !important; }
    [data-testid="stSidebar"] [data-testid="stRadio"] label { padding: .38rem .25rem; font-size: .98rem !important; }
    [data-testid="stSidebar"] [data-testid="stRadio"] label p { color:#F2F6FF !important; font-weight:600; }
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p { color:#C5D5EE !important; }
    [data-testid="stSidebar"] hr { border-color:#385071; }
    [data-testid="stMetric"] {
        background:#FFFFFF; border:1px solid #DCE5F0; border-radius:16px;
        padding:16px 18px; box-shadow:0 5px 16px rgba(23,43,77,.055);
        min-height:112px;
    }
    [data-testid="stMetricLabel"] p { color:#62738A !important; font-size:.88rem !important; font-weight:650 !important; }
    [data-testid="stMetricValue"] { color:#172B4D !important; font-size:1.8rem !important; font-weight:800 !important; }
    [data-testid="stMetricDelta"] { font-size:.82rem !important; }
    div[data-testid="stButton"] > button,
    div[data-testid="stDownloadButton"] > button,
    div[data-testid="stFormSubmitButton"] > button {
        min-height:48px; height:auto; padding:.62rem 1rem; border-radius:11px;
        border:1px solid #C8D5E6; background:#FFFFFF; color:#1E3554 !important;
        font-size:1rem !important; font-weight:750 !important; line-height:1.3 !important;
        white-space:normal !important; opacity:1 !important;
    }
    div[data-testid="stButton"] > button *,
    div[data-testid="stDownloadButton"] > button *,
    div[data-testid="stFormSubmitButton"] > button * { color:inherit !important; opacity:1 !important; }
    div[data-testid="stButton"] > button[kind="primary"],
    div[data-testid="stFormSubmitButton"] > button[kind="primary"] {
        background:#3157C8 !important; border-color:#3157C8 !important; color:#FFFFFF !important;
    }
    div[data-testid="stButton"] > button[kind="primary"] *,
    div[data-testid="stFormSubmitButton"] > button[kind="primary"] * { color:#FFFFFF !important; }
    div[data-testid="stButton"] > button:hover,
    div[data-testid="stDownloadButton"] > button:hover {
        border-color:#3157C8 !important; color:#2346AA !important; background:#EEF3FF !important;
    }
    div[data-testid="stButton"] > button[kind="primary"]:hover { background:#2448B4 !important; color:#FFFFFF !important; }
    div[data-testid="stButton"] > button:disabled { color:#8391A5 !important; background:#E9EEF5 !important; }
    [data-testid="stDataFrame"], [data-testid="stTable"] {
        border:1px solid #D8E2EF; border-radius:12px; overflow:hidden; background:#FFFFFF;
    }
    [data-testid="stDataFrame"] [role="grid"] { font-size: .96rem !important; }
    [data-testid="stDataFrame"] [role="columnheader"] { font-weight:750 !important; }
    [data-testid="stAlert"] { border-radius:13px; font-size:1rem; }
    [data-testid="stExpander"] { background:#FFFFFF; border:1px solid #DCE5F0; border-radius:13px; }
    [data-testid="stExpander"] summary { color:#203653 !important; font-weight:700 !important; font-size:1rem !important; }
    [data-testid="stSlider"] [data-testid="stTickBar"] { color:#52627A; }
    [data-baseweb="select"] > div { min-height:46px; border-radius:10px; border-color:#C8D5E6; }
    [data-baseweb="select"] * { color:#203653 !important; font-size:.98rem !important; }
    input, textarea { color:#203653 !important; font-size:1rem !important; }
    hr { border-color:#DCE5F0; }
    .hero-panel { background:linear-gradient(118deg,#172B4D 0%,#3157C8 72%,#0F8B8D 130%); border-radius:22px; padding:34px 36px; margin:0 0 24px; box-shadow:0 12px 28px rgba(35,66,130,.16); }
    .hero-kicker { color:#C8D9FF; font-size:.82rem; font-weight:800; letter-spacing:.13em; text-transform:uppercase; margin-bottom:10px; }
    .hero-title { color:#FFFFFF !important; font-size:2.45rem; line-height:1.15; font-weight:850; margin:0 0 12px; }
    .hero-copy { color:#EDF3FF !important; font-size:1.08rem; line-height:1.6; max-width:900px; margin:0; }
    .page-kicker { color:#0F8B8D; font-size:.78rem; font-weight:850; letter-spacing:.14em; text-transform:uppercase; margin-bottom:7px; }
    .page-subtitle { color:#5B6D84; font-size:1.05rem; line-height:1.55; margin:0 0 22px; }
    .section-kicker { color:#3157C8; font-size:.78rem; font-weight:850; letter-spacing:.12em; text-transform:uppercase; margin:18px 0 5px; }
    .module-card { background:#FFFFFF; border:1px solid #DCE5F0; border-radius:16px; padding:20px; min-height:155px; box-shadow:0 5px 16px rgba(23,43,77,.045); margin-bottom:14px; }
    .module-icon { font-size:1.7rem; margin-bottom:10px; }
    .module-title { color:#203653; font-size:1.08rem; font-weight:800; margin-bottom:7px; }
    .module-desc { color:#60728A; font-size:.94rem; line-height:1.5; }
    .game-cell-note { text-align:center; color:#60728A; font-size:.9rem; margin-top:8px; }
    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle, kicker="AI PROBLEM SOLVER"):
    st.markdown(
        f'<div class="page-kicker">{kicker}</div>'
        f'<h1 style="margin:0 0 9px 0">{title}</h1>'
        f'<div class="page-subtitle">{subtitle}</div>',
        unsafe_allow_html=True
    )


def section_header(title, description=None):
    st.markdown(f'<div class="section-kicker">{title}</div>', unsafe_allow_html=True)
    if description:
        st.caption(description)


def style_axis(ax, title=None, xlabel=None, ylabel=None):
    if title:
        ax.set_title(title, fontsize=13, fontweight="bold", color=INK, pad=12)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=10, color=MUTED, labelpad=8)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=10, color=MUTED, labelpad=8)
    ax.tick_params(axis="both", labelsize=9, colors=MUTED)
    ax.grid(axis="y", color=GRID, linewidth=.8, alpha=.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)
    ax.figure.patch.set_facecolor("white")
    ax.set_facecolor("white")
