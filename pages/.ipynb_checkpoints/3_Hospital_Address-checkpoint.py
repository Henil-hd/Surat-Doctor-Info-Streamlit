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

sd =doctor_data()

st.markdown(
    "<h1 style='color: #000066;'> 👨‍⚕️ Find Doctors 👩‍⚕️</h1>",
    unsafe_allow_html=True
)

st.write("**Search 👩‍⚕️ by Specialities :**")

md = st.selectbox(
"**Select Specialities (વિશેષતા પસંદ કરો) :**",
sorted(sd['Specialties'].dropna().unique())    
)

ad = st.selectbox(
"**Select Hospital Area (હોસ્પિટલ વિસ્તાર પસંદ કરો) :**",
sorted(sd['Address'].dropna().unique())    
)

filter_sd = sd [(sd['Specialties'] == md) & (sd['Address'] == ad)]

if st.button("View Doctors👨‍⚕️"):
    st.write("**Filter Doctors List**")
    st.dataframe(filter_sd)
    if not filter_sd.empty:
        st.success(f"{md} Doctors in {ad}")
    else:
        st.error(f"{md} Doctors are not in {ad} Please Check in Other Area")

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://i.pinimg.com/1200x/d2/2b/3d/d22b3d2ff7f59523f024630920c08d2c.jpg");
        background-repeat: no-repeat;
        background-position: center;
        background-size: cover;
        background-attachment: fixed;
    }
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

    div.stButton > button:active {
        transform: scale(0.97);
    }

    /* ===== Selectbox (Dropdown) ===== */
    div[data-testid="stSelectbox"] > div > div {
        background-color: #fff ;
        color:#1f77b4 ;
        border-radius: 8px;
        border: 2px solid #1f77b4;
    }

    div[data-testid="stSelectbox"] > div > div:hover {
        background-color: #b4d9e5;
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
        st.switch_page("pages/2_Specialities.py")
with col2:
    if st.button("Next ➡️"):
        st.switch_page("pages/4_Analisys.py")
