import pandas as pd
import streamlit as st

st.set_page_config(
    page_title = "Surat Doctor Information",
    page_icon = "🩺",
    layout = "wide",
    initial_sidebar_state="expanded"
)


@st.cache_data
def doctor_data():
    return pd.read_csv("SuratDoctors_info.csv")

if "sd" not in st.session_state:
    st.session_state.sd = doctor_data()

sd = st.session_state.sd

st.markdown(
    "<h1 style='color: #1f77b4;'> 👨‍⚕️ Find Doctors 👩‍⚕️</h1>",
    unsafe_allow_html=True
)

st.write("**You Cab See All Surat Hospital**")


md = st.selectbox(
"**Select Specialities (વિશેષતા પસંદ કરો) :**",
sorted(sd['Specialties'].dropna().unique())    
)

filter_sd = sd [(sd['Specialties'] == md) ]
count = sd [(sd['Specialties'] == md) ].shape[0]

if st.button("View Doctors List👨‍⚕️"):
    st.write("**Doctors List**")
    st.dataframe(filter_sd)
    st.success(f"Total {md} Doctors: {count}")

st.write("If You See Surat Area-wise Doctors, Click Next Button ")
st.write("( જો તમને સુરત ના વિસ્તાર મુજબ ડોક્ટરો જોવા ઇચ્છો છો, તો આગળ બટન પર ક્લિક કરો.)")

st.markdown(
    """
    <style>
    /* ===== Background Image ===== */
    .stApp {
        background-image: url("https://i.pinimg.com/1200x/19/ab/15/19ab15938f7cf5ffa97e268736d18df6.jpg");
        background-repeat: no-repeat;
        background-position: center;
        background-size: cover;
        background-attachment: fixed;
    }

    /* ===== Buttons ===== */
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
        background-color: #B6DCE2;
        border-color: black;
        color: #fff;
    }

    div.stButton > button:active {
        transform: scale(0.97);
    }

    /* ===== Selectbox (Dropdown) ===== */
    div[data-testid="stSelectbox"] > div > div {
        background-color: #ffffff ;
        color:#1f77b4 ;
        border-radius: 8px;
        border: 2px solid #1f77b4;
    }

    div[data-testid="stSelectbox"] > div > div:hover {
        background-color: #B6DCE2;
        border-color: #1f77b4;
        color: #fff;
        
    }
       
    </style>
    """,
    unsafe_allow_html=True
)


col1, col2 = st.columns(2)

with col1:
    if st.button("⬅️ Previous"):
        st.switch_page("pages/1_Medicalinfo.py")

with col2:
    if st.button("Next ➡️"):
        st.switch_page("pages/3_Hospital_Address.py")
