import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Surat Doctor Information",
    page_icon="🩺",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
@st.cache_data
def doctor_data():
    return pd.read_csv("SuratDoctors_info.csv")

sd = doctor_data()

# ---------------- LAYOUT ----------------
col1, col2 = st.columns([3, 1])

# ---------------- MAIN CONTENT ----------------
with col1:
    st.title("👨‍⚕️ Speciality-wise Doctors Analysis")

    # Count doctors per specialty
    speciality_count = (
        sd["Specialties"]
        .value_counts()
        .sort_values(ascending=True)
    )

    st.subheader("📊 Number of Doctors per Speciality")

    # -------- HORIZONTAL BAR CHART (BEST) --------
    bar_fig = px.bar(
        speciality_count,
        x=speciality_count.values,
        y=speciality_count.index,
        orientation="h",
        labels={
            "x": "Number of Doctors",
            "y": "Speciality"
        },
        title="Doctor Count by Speciality"
    )

    st.plotly_chart(bar_fig, use_container_width=True)

    # -------- PARETO CHART --------
    st.subheader("📈 Pareto Analysis (Cumulative Distribution)")

    cum_percent = speciality_count.cumsum() / speciality_count.sum() * 100

    pareto_fig = go.Figure()

    pareto_fig.add_bar(
        x=speciality_count.index,
        y=speciality_count.values,
        name="Doctor Count"
    )

    pareto_fig.add_scatter(
        x=speciality_count.index,
        y=cum_percent,
        name="Cumulative %",
        yaxis="y2",
        mode="lines+markers"
    )

    pareto_fig.update_layout(
        title="Pareto Chart of Doctor Specialties",
        xaxis_title="Speciality",
        yaxis_title="Doctor Count",
        yaxis2=dict(
            title="Cumulative %",
            overlaying="y",
            side="right",
            range=[0, 100]
        ),
        legend=dict(x=0.01, y=0.99)
    )

    st.plotly_chart(pareto_fig, use_container_width=True)

    # -------- TREEMAP --------
    st.subheader("🌳 Doctor Distribution Treemap")

    tree_fig = px.treemap(
        sd,
        path=["Specialties"],
        title="Doctor Distribution by Speciality"
    )

    st.plotly_chart(tree_fig, use_container_width=True)
    
    if st.button("⬅️ Back"):
        st.switch_page("pages/3_Hospital_Address.py")
# ---------------- SIDEBAR ----------------
with col2:
    st.subheader("📌 Summary")

    st.metric("Total Doctors", len(sd))
    st.metric("Total Specialities", sd["Specialties"].nunique())

    top_speciality = sd["Specialties"].value_counts().idxmax()
    st.metric("Most Common Speciality", top_speciality)
    


st.markdown(
    """
    <style>
     div.stButton > button {
        width: 100%;
        color: #1f77b4;
        border-radius: 8px;
        border: 2px solid #1f77b4;
        padding: 0.6em 1em;
        font-size: 16px;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        background-color: #b4d9e5;
        border-color: black;
        color: #fff ;
    }
 </style>
    """,
    unsafe_allow_html=True
)