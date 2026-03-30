import streamlit as st
from utils.health_bot import get_adult_care
# ✅ PAGE CONFIG FIRST
st.set_page_config(page_title="Adult Care", layout="wide")
st.markdown('<div class="section-title">👨‍⚕️ Adult Care</div>', unsafe_allow_html=True)
from utils.style import apply_styles
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

mode = st.sidebar.toggle("🌙 Dark Mode", value=True)

st.session_state.theme = "dark" if mode else "light"

from utils.style import apply_styles
apply_styles(st.session_state.theme)

# ---------------- INPUT UI ----------------
st.markdown("### 🧠 How are you feeling today?")

user_input = st.text_input(
    "Describe your feelings (e.g., stressed, anxious, tired):"
)

col1, col2 = st.columns([1, 4])

with col1:
    get_btn = st.button("Get Advice")

# ---------------- LOGIC ----------------
if get_btn:

    if user_input:

        advice = get_adult_care(user_input)

        # ---------------- RESULT CARD ----------------
        st.markdown("## 💬 Personalized Advice")

        st.markdown(f"""
<div class="card">
<h3>👨‍⚕️ Advice</h3>

<p style="font-size:18px;">{advice}</p>
</div>
""", unsafe_allow_html=True)

    else:
        st.warning("⚠️ Please describe how you feel")

# ---------------- QUICK OPTIONS ----------------
st.markdown("---")
st.markdown("### ⚡ Quick Suggestions")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("😟 Anxiety"):
        advice = get_adult_care("anxious")
        st.markdown(f'<div class="card">{advice}</div>', unsafe_allow_html=True)

with col2:
    if st.button("😴 Tired"):
        advice = get_adult_care("tired")
        st.markdown(f'<div class="card">{advice}</div>', unsafe_allow_html=True)

with col3:
    if st.button("😔 Sad"):
        advice = get_adult_care("sad")
        st.markdown(f'<div class="card">{advice}</div>', unsafe_allow_html=True)