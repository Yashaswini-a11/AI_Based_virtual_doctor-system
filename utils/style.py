def apply_styles(mode="dark"):
    import streamlit as st

    if mode == "dark":
        bg = "linear-gradient(135deg, #0f172a, #1e293b)"
        text = "white"
        card = "rgba(255,255,255,0.05)"
        input_bg = "white"
        input_text = "black"
    else:
        bg = "#f8fafc"
        text = "#0f172a"
        card = "rgba(0,0,0,0.05)"
        input_bg = "#ffffff"
        input_text = "#000000"

    st.markdown(f"""
    <style>

    .stApp {{
        background: {bg};
        color: {text} !important;
        font-family: 'Segoe UI', sans-serif;
    }}

    h1, h2, h3, h4, h5, h6, p, span, div, label {{
        color: {text} !important;
    }}

    textarea, input {{
        background-color: {input_bg} !important;
        color: {input_text} !important;
        border-radius: 10px;
        padding: 10px;
    }}

    section[data-testid="stSidebar"] {{
        background-color: {"#111827" if mode=="dark" else "#e2e8f0"} !important;
    }}

    .main-title {{
        font-size: 50px;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #38bdf8, #22c55e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    .section-title {{
        font-size: 28px;
        font-weight: bold;
        color: {"#38bdf8" if mode=="dark" else "#2563eb"} !important;
    }}

    .card {{
        background: {card};
        backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.2);
        transition: 0.3s;
    }}

    .card:hover {{
        transform: scale(1.03);
    }}

    div.stButton > button {{
        background: linear-gradient(90deg, #22c55e, #38bdf8);
        color: white !important;
        border-radius: 10px;
    }}

    </style>
    """, unsafe_allow_html=True)