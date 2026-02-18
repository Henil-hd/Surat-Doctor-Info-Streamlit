import streamlit as st
import pandas as pd

# ---------- Page Config ----------
st.set_page_config(
    page_title="Medical Information | Surat",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Global Responsive CSS ----------
st.markdown(
    """
    <style>
    /* App background */
    .stApp {
        background-image: url("https://i.pinimg.com/736x/4f/01/62/4f0162e76ce692b04c4e7e1794326a23.jpg");
        background-repeat: no-repeat;
        background-position: center;
        background-size: cover;
        background-attachment: fixed;
    }

    /* Headings */
    h1 {
        font-size: clamp(26px, 4vw, 40px);
    }

    h3 {
        font-size: clamp(18px, 3vw, 26px);
    }

    /* Text */
    p, li {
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

    /* Images */
    img {
        max-width: 100%;
        height: auto;
        border-radius: 12px;
    }

    /* Mobile optimization */
    @media (max-width: 768px) {
        .stApp {
            background-attachment: scroll;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Layout ----------
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("## 💊 Medical Information")
    st.info("⚠️ **Medical Conditions and Specialities are the same**")

    st.subheader("📋 Medical Conditions & Specialities")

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
            "ડાયાબિટીસ, થાઇરોઇડ, હોર્મોનલ સમસ્યાઓના ડૉક્ટર",
            "કાન, નાક અને ગળા ના ડૉક્ટર",
            "પેટ, લીવર અને પાચન તંત્રના ડૉક્ટર",
            "કિડની ના ડૉક્ટર",
            "મગજ અને કરોડરજ્જુ સર્જરી ના ડૉક્ટર",
            "મગજ અને નસોના ડૉક્ટર",
            "હાડકા અને સાંધા ના ડૉક્ટર",
            "બાળરોગ સર્જન",
            "બાળરોગ ના ડૉક્ટર",
            "કેન્સર સર્જરી ના ડૉક્ટર",
            "એક્સ-રે, CT, MRI, અલ્ટ્રાસાઉન્ડ ના ડૉક્ટર",
            "ફિઝીયોથેરાપી ડૉક્ટર",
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

# ---------- Navigation Buttons ----------
nav_col1, nav_col2 = st.columns(2)

with nav_col1:
    if st.button("⬅️ Back"):
        st.switch_page("Home.py")

with nav_col2:
    if st.button("Next ➡️"):
        st.switch_page("pages/2_Specialities.py")

# ---------- Footer ----------
st.caption("Version 1.2.0 • Fully Responsive • Mobile Friendly")
