import streamlit as st
import pandas as pd

# ---------- Page Config ----------
st.set_page_config(
    page_title="Surat Doctor Information",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Global Responsive CSS ----------
st.markdown(
    """
    <style>
    /* App Background */
    .stApp {
        background:
            linear-gradient(
                rgba(255, 255, 255, 0.88),
                rgba(255, 255, 255, 0.88)
            ),
            url("https://i.pinimg.com/1200x/7f/ac/47/7fac475e1a4af4071f103cd3beb8cebb.jpg");
        background-repeat: no-repeat;
        background-position: center;
        background-size: 700px 500px;
        background-attachment: fixed;
    }

    /* Headings */
    h1 {
        font-size: clamp(28px, 4vw, 42px);
    }

    /* Paragraph text */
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

    /* Responsive image */
    img {
        max-width: 100%;
        height: auto;
        border-radius: 12px;
    }

    /* Mobile adjustments */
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
    st.markdown(
        "<h1 style='color: #1f77b4;'>🩺 Surat Doctor Information 🏥</h1>",
        unsafe_allow_html=True
    )

    st.write("""
    **Find Your Doctor Easily**

    **Enter Medical Specialities or Conditions**  
    **and view details like:**
    - Doctor Name
    - Doctor Designation
    - Hospital Information
    - Hospital Address
    """)

    st.write("👨‍⚕️ Doctors | 🏥 Hospitals | 🩺 Medical Conditions")

with col2:
    st.image(
        "https://i.pinimg.com/1200x/db/78/e7/db78e7ced36b7206eff6897b66ae95f2.jpg",
        use_container_width=True
    )

st.markdown("---")

# ---------- Navigation Button ----------
if st.button("Next ➡️"):
    st.switch_page("pages/1_Medicalinfo.py")

