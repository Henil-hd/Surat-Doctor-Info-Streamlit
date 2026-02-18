import streamlit as st

st.set_page_config(
    page_title = "Surat Doctor Information",
    page_icon = "🩺",
    layout = "wide",
    initial_sidebar_state="expanded"
)
st.markdown(
    "<h1 style='color: #1f77b4;'>🩺 Surat Doctor Information 🏥</h1>",
    unsafe_allow_html=True
)


st.markdown(
    """
    <style>
    .stApp {

    background:
            linear-gradient(
                rgba(255, 255, 255, 0.85),
                rgba(255, 255, 255, 0.85)
            ),
       
         url("https://i.pinimg.com/1200x/7f/ac/47/7fac475e1a4af4071f103cd3beb8cebb.jpg");
        background-repeat: no-repeat;
        background-position: left center;
        background-size: 700px 500px;
        background-attachment: fixed;

    }
    </style>
    """,
    unsafe_allow_html=True
)

st.write("""
**Find Your Doctor**

**You Can Enter Specialities (Medical Condition)** 
            **&**
            
**Here you can View:**
- Doctor Name
- Doctor Designation
- Hospital information
- Hospital Address
""")

st.write("👨‍⚕️ Doctors | 🏥 Hospitals | 🩺 Medical Conditions")

st.markdown(
    """
    <style>
    @keyframes float {
        0%   { transform: translateY(5px); }
        50%  { transform: translateY(-10px); }
        100% { transform: translateY(5px); }
    }

    .float-img {
        animation: float 3s ease-in-out infinite;
        will-change: transform;
    }

    .img1 {
        position: fixed;
        right: 30px;
        top: 15%;
        width: min(450px, 90vw);
        z-index: 999;
    }
    </style>

    <img class="img1 float-img"
         src="https://i.pinimg.com/1200x/db/78/e7/db78e7ced36b7206eff6897b66ae95f2.jpg">
    """,
    unsafe_allow_html=True
)

st.write("   ")
if st.button("Next ➡️"):
    st.switch_page("pages/1_Medicalinfo.py")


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