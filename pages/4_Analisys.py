import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Surat Doctor Information",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_doctor_data():
    return pd.read_csv("SuratDoctors_info.csv")

sd = load_doctor_data()

# ---------------- GLOBAL RESPONSIVE CSS ----------------
st.markdown(
    """
    <style>
    /* App background */
    .stApp {
        background-color: #ffffff;
    }

    /* Headings */
    h1 {
        font-size: clamp(24px, 4vw, 42px);
    }

    h3 {
        font-size: clamp(18px, 3vw, 26px);
    }

    /* Text */
    p {
        font-size: clamp(14px, 2vw, 18px);
    }

    /* Buttons */
    div.stButton > button {
        width: 100%;
        color: #1f77b4;
        border-radius: 10px;
        border: 2px solid #1f77b4;
        padding: 0.7em 1em;
        font-size: clamp(14px, 2vw, 16px);
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        background-color: #b4d9e5;
        border-color: black;
        color: #fff;
    }

    /* Metrics */
    div[data-testid="metric-container"] {
        background-color: #f7f9fb;
        border-radius: 10px;
        padding: 10px;
        margin-bottom: 10px;
    }

    /* Mobile fix */
    @media (max-width: 768px) {
        .stApp {
            padding: 0.5rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- LAYOUT ----------------
main_col, side_col = st.columns([3, 1])

# ---------------- MAIN CONTENT ----------------
with main_col:
    st.markdown("## 👨‍⚕️ Speciality-wise Doctors Analysis")

    # Count doctors per speciality
    speciality_count = (
        sd["Specialties"]
        .value_counts()
        .sort_values(ascending=True)
    )

    # -------- HORIZONTAL BAR CHART --------
    st.subheader("📊 Number of Doctors per Speciality")

    bar_fig = px.bar(
        speciality_count,
        x=speciality_count.values,
        y=speciality_count.index,
        orientation="h",
        labels={"x": "Number of Doctors", "y": "Speciality"},
        title="Doctor Count by Speciality",
    )

    bar_fig.update_layout(
        height=600,
        margin=dict(l=20, r=20, t=60, b=20)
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
        legend=dict(orientation="h", yanchor="bottom", y=1.02),
        height=550,
        margin=dict(l=20, r=20, t=60, b=40)
    )

    st.plotly_chart(pareto_fig, use_container_width=True)

    # -------- TREEMAP --------
    st.subheader("🌳 Doctor Distribution Treemap")

    tree_fig = px.treemap(
        sd,
        path=["Specialties"],
        title="Doctor Distribution by Speciality"
    )

    tree_fig.update_layout(
        margin=dict(l=10, r=10, t=50, b=10)
    )

    st.plotly_chart(tree_fig, use_container_width=True)

    # -------- Navigation --------
    if st.button("⬅️ Back"):
        st.switch_page("pages/3_Hospital_Address.py")

# ---------------- SIDEBAR / SUMMARY ----------------
with side_col:
    st.subheader("📌 Summary")

    st.metric("Total Doctors", len(sd))
    st.metric("Total Specialities", sd["Specialties"].nunique())

    top_speciality = sd["Specialties"].value_counts().idxmax()
    st.metric("Most Common Speciality", top_speciality)
