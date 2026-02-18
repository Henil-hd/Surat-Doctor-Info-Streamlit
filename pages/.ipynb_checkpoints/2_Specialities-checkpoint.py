import pandas as pd
import streamlit as st

# ---------- Page Config ----------
st.set_page_config(
    page_title="Surat Doctor Information",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Load Data (Cached) ----------
@st.cache_data
def load_doctor_data():
    return pd.read_csv("SuratDoctors_info.csv")

if "sd" not in st.session_state:
    st.session_state.sd = load_doctor_data()

sd = st.session_state.sd

# ---------- Global Responsive CSS ----------
st.markdown(
    """
    <style>
    /* ===== App Background ===== */
    .stApp {
        background-image: url("https://i.pinimg.com/1200x/19/ab/15/19ab15938f7cf5ffa97e268736d18df6.jpg");
        background-repeat: no-repeat;
        background-position: center;
        background-size: cover;
        background-attachment: fixed;
    }

    /* ===== Headings ===== */
    h1 {
        font-size: clamp(26px, 4vw, 42px);
    }

    /* ===== Text ===== */
    p {
        font-size: clamp(14px, 2vw, 18px);
    }

    /* ===== Buttons ===== */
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
        background-color: #B6DCE2;
        border-color: black;
        color: #fff;
    }

    div.stButton > button:active {
        transform: scale(0.97);
    }

    /* ===== Selectbox ===== */
    div[data-testid="stSelectbox"] > div > div {
        background-color: #ffffff;
        color: #1f77b4;
        border-radius: 8px;
        border: 2px solid #1f77b4;
    }

    /* ===== Dataframe ===== */
    .stDataFrame {
        font-size: clamp(13px, 1.8vw, 16px);
    }

    /* ===== Mobile Fix ===== */
    @media (max-width: 768px) {
        .stApp {
            background-attachment: scroll;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Page Title ----------
st.markdown(
    "<h1 style='color:#1f77b4;'>👨‍⚕️ Find Doctors 👩‍⚕️</h1>",
    unsafe_allow_html=True
)

st.write("**You can see all Surat hospitals and doctors by speciality**")

# ---------- Select Speciality ----------
md = st.selectbox(
    "**Select Specialities (વિશેષતા પસંદ કરો):**",
    sorted(sd["Specialties"].dropna().unique())
)

filtered_sd = sd[sd["Specialties"] == md]
count = filtered_sd.shape[0]

# ---------- Action Button ----------
if st.button("View Doctors List 👨‍⚕️"):
    st.subheader("📋 Doctors List")
    st.dataframe(filtered_sd, use_container_width=True)
    st.success(f"Total {md} Doctors: {count}")

# ---------- Navigation Text ----------
st.write(
    "If you want to see Surat area-wise doctors, click the **Next** button 👇"
)
st.write(
    "( જો તમને સુરત ના વિસ્તાર મુજબ ડોક્ટરો જોવા હોય તો આગળ બટન ક્લિક કરો )"
)

st.markdown("---")

# ---------- Navigation Buttons ----------
nav_col1, nav_col2 = st.columns(2)

with nav_col1:
    if st.button("⬅️ Previous"):
        st.switch_page("pages/1_Medicalinfo.py")

with nav_col2:
    if st.button("Next ➡️"):
        st.switch_page("pages/3_Hospital_Address.py")
