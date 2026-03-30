import streamlit as st
st.set_page_config(page_title="AI Doctor", layout="wide")

from utils.style import apply_styles

# theme toggle
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

mode = st.sidebar.toggle("🌙 Dark Mode", value=True)
st.session_state.theme = "dark" if mode else "light"

apply_styles(st.session_state.theme)

# ---------------- HEADER ----------------
st.markdown('<div class="main-title">🧠 AI Based Virtual Doctor System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Smart Health Prediction & Care Assistant</div>', unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🧠 AI Based Virtual Doctor System")
st.sidebar.success("Navigate below 👇")

# ---------------- HERO ----------------
st.markdown("### Your Personal Health Assistant")
st.write("Get instant insights about your health using AI")

# ---------------- FEATURE CARDS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
    <h3>🩺 Disease Prediction</h3>
    <p>Predict diseases based on symptoms using AI model.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    <h3>💊 Medications & Care</h3>
    <p>Get precautions and medicines for better recovery.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    <h3>👨‍⚕️ Adult Care</h3>
    <p>Advice for stress, anxiety, and daily health.</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- EXAMPLES ----------------
st.markdown("---")
st.markdown("### 💡 Try Example Inputs")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="card">🤒 fever cough headache</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">🤢 stomach pain vomiting</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card">😟 i am feeling anxious</div>', unsafe_allow_html=True)

# ---------------- CTA ----------------
st.markdown("---")
st.success("👉 Use the sidebar to explore Prediction & Adult Care pages")

# ---------------- FOOTER ----------------
st.markdown("""
---
<center style="color:gray;">
Built with using AI & Streamlit
</center>
""", unsafe_allow_html=True)