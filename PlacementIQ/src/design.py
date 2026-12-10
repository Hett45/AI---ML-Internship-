"""Responsive product UI with accessible motion and local system fonts."""
from contextlib import contextmanager
from html import escape
import streamlit as st

def apply_design():
    st.markdown("""<style>
    :root {--surface:#17172b;--line:#343452;--accent:#b7a1ff;}
    .stApp {background:radial-gradient(ellipse at 85% 0%,#302052 0%,transparent 45%),radial-gradient(ellipse at 5% 80%,#102d3b 0%,transparent 48%),#0c0d19;color:#edf0f5;font-family:Inter,'Segoe UI',Arial,sans-serif;}
    .block-container {max-width:1600px;padding:5rem 2.5rem 4rem;}
    [data-testid="stAppDeployButton"], .stAppDeployButton {display:none!important;}
    [data-testid="stHeader"] {background:rgba(12,13,25,.88);backdrop-filter:blur(14px);}
    button[kind="primary"] {background:linear-gradient(110deg,#b5a1ff,#7edee6)!important;color:#131025!important;border:0!important;}
    [data-baseweb="tab"][aria-selected="true"] {color:#c5b6ff;}
    h1,h2,h3 {font-family:Inter,'Segoe UI',Arial,sans-serif!important;font-weight:650!important;letter-spacing:-.035em;}
    h1 {font-size:clamp(1.7rem,3vw,2.6rem)!important;} h2 {font-size:1.4rem!important;}
    [data-testid="stSidebar"] {background:linear-gradient(165deg,#1d1932 0%,#111322 65%,#10222b 100%);border-right:1px solid var(--line);}
    [data-testid="stSidebar"] [role="radiogroup"] {gap:4px;}
    [data-testid="stSidebar"] [role="radiogroup"] label {padding:10px 12px;border-radius:8px;transition:background .2s;min-height:44px;}
    [data-testid="stSidebar"] [role="radiogroup"] label:hover {background:#2c2744;}
    [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background:linear-gradient(100deg,#493273,#233b55);color:#f2ecff;border-left:3px solid var(--accent);}
    [data-testid="stMetric"] {background:linear-gradient(135deg,rgba(64,45,96,.72),rgba(22,32,49,.92));box-shadow:0 8px 28px #00000020;border:1px solid #504268;padding:20px;border-radius:12px;transition:transform .2s,border-color .2s;}
    [data-testid="stMetric"]:hover {transform:translateY(-3px);border-color:#b7a1ff;box-shadow:0 8px 30px #9972ff18;}
    [data-testid="stMetricValue"] {font-variant-numeric:tabular-nums;font-weight:650;letter-spacing:-.04em;font-size:clamp(1.6rem,2.8vw,2.3rem);}
    [data-testid="stForm"], [data-testid="stExpander"] {background:var(--surface);border:1px solid var(--line);border-radius:12px;}
    .stButton button,.stDownloadButton button {border-radius:8px;min-height:44px;transition:transform .16s,border-color .16s;}
    .stButton button:hover,.stDownloadButton button:hover {transform:translateY(-2px);border-color:var(--accent);}
    button:focus-visible,a:focus-visible {outline:2px solid var(--accent)!important;outline-offset:3px;}
    .brand {font-size:1.6rem;font-weight:750;letter-spacing:-.07em;}.brand span{color:var(--accent);}
    .eyebrow {font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;color:#a2abb9;margin:8px 0 24px;}
    .section-label {margin:24px 0 16px;font-size:.85rem;font-weight:600;color:#cad0da;}
    .steps {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:12px 0 24px;}
    .step {padding:16px;border:1px solid var(--line);border-radius:10px;background:var(--surface);font-size:.85rem;}
    .step b {display:block;color:var(--accent);margin-bottom:5px;}
    .scan {display:flex;align-items:center;gap:14px;padding:20px;background:linear-gradient(110deg,#302345,#163240);border:1px solid #68508d;border-radius:12px;margin:12px 0;}
    .scan i {width:22px;height:22px;border:2px solid #68508d;border-top-color:var(--accent);border-radius:50%;animation:spin .8s linear infinite;flex-shrink:0;}
    [data-testid="stMainBlockContainer"] {animation:enter .28s ease-out;}
    @keyframes enter {from{opacity:.3;transform:translateY(7px)}to{opacity:1;transform:translateY(0)}}
    @keyframes spin {to{transform:rotate(360deg)}}
    @media(min-width:1800px){.block-container{max-width:1760px;}}
    @media(max-width:1024px){.block-container{padding:4.5rem 1.5rem 3rem;}[data-testid="stHorizontalBlock"]{flex-wrap:wrap;}[data-testid="stColumn"]{min-width:240px;flex:1 1 240px;}}
    @media(max-width:640px){.block-container{padding:4.5rem .8rem 3rem;}.steps{grid-template-columns:1fr;gap:8px;}.step{padding:12px;}[data-testid="stHorizontalBlock"]{flex-direction:column;}[data-testid="stColumn"]{width:100%!important;min-width:0!important;flex:1 1 auto!important;}[data-testid="stMetric"]{padding:16px;}[data-testid="stMetricValue"]{white-space:normal;}h1{overflow-wrap:anywhere;}}
    @media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important;}}
    </style>""", unsafe_allow_html=True)

def hero():
    st.caption("Select a task below or open the navigation menu to access all tools.")

def section(text):
    st.markdown(f'<div class="section-label">{escape(text)}</div>', unsafe_allow_html=True)

def steps():
    st.markdown('<div class="steps"><div class="step"><b>01 · Enter details</b>Use your academic percentages and experience.</div><div class="step"><b>02 · Run analysis</b>Submit your profile to the selected tool.</div><div class="step"><b>03 · Review results</b>Read the estimate, limitations and next steps.</div></div>', unsafe_allow_html=True)

@contextmanager
def analyzing(message="Analyzing your profile"):
    placeholder = st.empty()
    placeholder.markdown(f'<div class="scan" role="status" aria-live="polite"><i aria-hidden="true"></i><span>{escape(message)}…</span></div>', unsafe_allow_html=True)
    try:
        with st.spinner(message, show_time=True):
            yield
    finally:
        placeholder.empty()
