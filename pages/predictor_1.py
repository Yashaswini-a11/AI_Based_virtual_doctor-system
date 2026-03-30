import streamlit as st
from utils.health_bot import extract_symptoms, predict_top2_hybrid, load_data, get_training_data, train_random_forest
import matplotlib.pyplot as plt
from utils.style import apply_styles
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
# ✅ PAGE CONFIG FIRST
st.set_page_config(page_title="Prediction", layout="wide")
st.markdown('<div class="section-title">🩺 Disease Prediction</div>', unsafe_allow_html=True)
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

mode = st.sidebar.toggle("🌙 Dark Mode", value=True)

st.session_state.theme = "dark" if mode else "light"

from utils.style import apply_styles
apply_styles(st.session_state.theme)
# ---------------- LOAD DATA ----------------
load_data()
training = get_training_data()
rf_model = train_random_forest()
# ---------------- GRAPH FUNCTIONS ----------------
def plot_confidence_advanced(results):
    diseases = [r["disease"] for r in results]
    scores = [r["confidence"] for r in results]

    fig = px.bar(
        x=diseases,
        y=scores,
        text=scores,
        color=diseases,
        title="🧠 Prediction Confidence"
    )

    fig.update_traces(textposition='outside')
    fig.update_layout(
        xaxis_title="Diseases",
        yaxis_title="Confidence (%)"
    )

    st.plotly_chart(fig, use_container_width=True)

def plot_donut(results):
    labels = [r["disease"] for r in results]
    values = [r["confidence"] for r in results]

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.5   
    )])

    fig.update_layout(title="🩺 Disease Probability Distribution")

    st.plotly_chart(fig, use_container_width=True)
def plot_heatmap(symptoms, results, training):
    data = []

    for r in results:
        disease = r["disease"]
        row = training[training["prognosis"] == disease]

        if not row.empty:
            row = row.iloc[0]
            disease_symptoms = row[:-1][row[:-1] == 1].index.tolist()

            for s in symptoms:
                data.append({
                    "Disease": disease,
                    "Symptom": s,
                    "Match": 1 if s in disease_symptoms else 0
                })

    df = pd.DataFrame(data)

    fig = px.density_heatmap(
        df,
        x="Symptom",
        y="Disease",
        z="Match",
        color_continuous_scale="Viridis",
        title="🔥 Symptom Match Heatmap"
    )

    st.plotly_chart(fig, use_container_width=True)
def plot_radar(results):
        categories = [r["disease"] for r in results]
        values = [r["confidence"] for r in results]

        fig = go.Figure()

        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself'
        ))

        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True)),
            title="📊 Disease Comparison Radar"
        )

        st.plotly_chart(fig, use_container_width=True)

# ---------------- INPUT ----------------
user_input = st.text_area("📝 Enter your symptoms:")

if st.button("Predict"):

    symptoms = extract_symptoms(user_input)

    if len(symptoms) < 2:
        st.warning("Please enter at least 2 symptoms")
    else:
        st.success(f"Detected: {', '.join(symptoms)}")

        results = predict_top2_hybrid(symptoms,rf_model)

        st.markdown("## 🩺 Top 2 Diseases")

        # ---------------- RESULTS (GLASS CARDS) ----------------
        for i, r in enumerate(results):
            medal = "🥇" if i == 0 else "🥈"

            st.markdown(f"""
<div class="card">
<h3>{medal} {r['disease']} ({r['confidence']}%)</h3>

<p><b>📖 Description:</b> {r['description']}</p>

<p><b>🛡️ Precautions:</b> {", ".join(r['precautions'])}</p>

<p><b>💊 Medications:</b> {", ".join(r['medications'])}</p>
</div>
""", unsafe_allow_html=True)

            st.progress(min(int(r["confidence"]), 100))
            st.markdown("<br>", unsafe_allow_html=True)

        # ---------------- GRAPHS ----------------
        st.markdown("## 📊 Advanced Analysis")

        plot_confidence_advanced(results)
        plot_donut(results)
        plot_radar(results)
        plot_heatmap(symptoms, results, training)
        # ---------------- METRIC ----------------
        top = results[0]["confidence"]
        st.metric("Prediction Confidence", f"{top}%")