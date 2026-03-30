import streamlit as st
# ✅ PAGE CONFIG FIRST
st.set_page_config(page_title="About", layout="wide")
st.markdown('<div class="section-title">📊 About Project</div>', unsafe_allow_html=True)

from utils.style import apply_styles

# theme toggle
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

mode = st.sidebar.toggle("🌙 Dark Mode", value=True)
st.session_state.theme = "dark" if mode else "light"

apply_styles(st.session_state.theme)
# ---------------- INTRO ----------------
st.markdown("""
<div class="card">
<h2>🧠 AI Doctor Chatbot</h2>

<p>
This project is an AI-powered healthcare assistant designed to predict diseases 
based on user symptoms and provide relevant precautions, medications, and lifestyle advice.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------- FEATURES ----------------
st.markdown("## 🔍 Features")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
<div class="card">
✔ Symptom-based disease prediction  
✔ Hybrid AI model (Rule + Dataset)  
✔ Real-time confidence visualization  
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown("""
<div class="card">
✔ Adult care advice system  
✔ Interactive chatbot UI  
✔ Data visualization (graphs & charts)  
</div>
""", unsafe_allow_html=True)

# ---------------- TECH STACK ----------------
st.markdown("## ⚙️ Tech Stack")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="card">🐍 Python</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">🤖 Machine Learning</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card">🧠 NLP</div>', unsafe_allow_html=True)

with col4:
    st.markdown('<div class="card">📊 Streamlit</div>', unsafe_allow_html=True)

# ---------------- WORKFLOW ----------------
st.markdown("## 🔄 System Workflow")

st.markdown("""
<div class="card">
User Input → Symptom Extraction → Hybrid Prediction Model →  
Disease Output → Precautions & Medications → Visualization
</div>
""", unsafe_allow_html=True)

# ---------------- DISCLAIMER ----------------
st.markdown("## ⚠️ Disclaimer")

st.markdown("""
<div class="card">
This system provides AI-based suggestions and is not a substitute for professional medical advice.  
Always consult a qualified doctor for accurate diagnosis and treatment.
</div>
""", unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
---
<center style="color:gray;">
Developed using AI & Streamlit | BTech Project
</center>
""", unsafe_allow_html=True)