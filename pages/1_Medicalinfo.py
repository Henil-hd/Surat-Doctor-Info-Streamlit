import streamlit as st
import pandas as pd

# ---------- Page Config ----------
st.set_page_config(
    page_title="Surat Doctor Information",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Background ----------
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://i.pinimg.com/736x/4f/01/62/4f0162e76ce692b04c4e7e1794326a23.jpg");
        background-repeat: no-repeat;
        background-position: center;
        background-size: cover;
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Layout ----------
col1, col2 = st.columns([3, 1])

with col1:
    st.title("💊 Medical Information 💊")
    st.write("**⚠️ Note: Medical Condition And Specialities are Same**")

    st.subheader("💊 Medical Condition")

    data = {
        "Specialty": [
            "ANAESTHESIA", "CARDIOLOGY", "CARDIOTHORACIC AND VASCULAR SURGERY",
            "DENTAL & MAXILLOFACIAL SURGERY", "DERMATOLOGY",
            "ENDOCRINOLOGY", "ENT", "GASTROENTEROLOGY", "NEPHROLOGY",
            "NEURO SURGERY", "NEUROLOGY", "ORTHOPEDIC", "PEDIATRIC SURGERY",
            "PEDIATRICS", "SURGICAL ONCOLOGY", "RADIOLOGY", "PHYSIOTHERAPY",
            "PLASTIC SURGEON", "SPINE SURGEON"
        ],
        "Description (Gujarati)": [
            "તબીબી પ્રક્રિયાઓ દરમિયાન દવા લેવાથી થાય છે જેથી વ્યક્તિને દુખાવો ન થાય",
            "હૃદય રોગ ના ડૉક્ટર",
            "હૃદય, ફેફસાં, રક્ત વાહિનીઓના સર્જરી ના ડૉક્ટર",
            "દાંત, મોં, જડબા અને ચહેરાની સર્જરી ના ડૉક્ટર",
            "ત્વચારોગ વિજ્ઞાની ડૉક્ટર",
            "ડાયાબિટીસ, થાઇરોઇડ ડિસઓર્ડર, હોર્મોનલ ઇમ્બાલન, વૃદ્ધિ વિકૃતિ ના ડૉક્ટર",
            "કાન, નાક અને ગળા ના ડૉક્ટર",
            "ગેસ્ટ્રોએન્ટેરોલોજિસ્ટ પેટ, લીવર અને પાચન ના ડૉક્ટર",
            "કિડની ના ડૉક્ટર",
            "મગજ, કરોડરજ્જુ સર્જરી ના ડૉક્ટર",
            "મગજ, કરોડરજ્જુ ના ડૉક્ટર",
            "હાડકા અને સાંધા ના ડૉક્ટર",
            "બાળરોગ સર્જન",
            "બાળરોગ ના ડૉક્ટર",
            "કેન્સર ની સર્જરી ના ડૉક્ટર",
            "એક્સ-રે, સીટી સ્કેન, એમઆરઆઈ, અલ્ટ્રાસાઉન્ડ, પીઈટી સ્કેન ના ડૉક્ટર",
            "ફિઝીયોથેરાપી ડોકટર",
            "પ્લાસ્ટિક સર્જન",
            "કરોડરજ્જુ અને પીઠ ના ડૉક્ટર"
        ]
    }

    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)

with col2:
    st.image(
        "https://i.pinimg.com/736x/15/9b/bb/159bbb90ef1593779523e557789446a2.jpg",
        use_container_width=True
    )

st.markdown("---")
nav_col1, nav_col2 = st.columns(2)

with nav_col1:
    if st.button("⬅️ Back"):
        st.switch_page("Home.py")        # change to your previous page path

with nav_col2:
    if st.button("Next ➡️"):
        st.switch_page("pages/2_Specialities.py")  # change to your next page path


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