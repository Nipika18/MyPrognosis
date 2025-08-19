import streamlit as st

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Prognosis - AI Health Companion",
    page_icon="🩺",
    layout="wide"
)

# --- CUSTOM CSS ---
st.markdown("""
    <style>
        .main {
            background-color: #f9f9f9;
        }
        .title {
            font-size: 48px;
            font-weight: bold;
            color: #2c3e50;
            text-align: center;
            margin-bottom: 0px;
        }
        .subtitle {
            font-size: 20px;
            text-align: center;
            color: #555;
            margin-bottom: 30px;
        }
        .section-title {
            font-size: 28px;
            font-weight: bold;
            color: #2c3e50;
            margin-top: 40px;
            margin-bottom: 20px;
        }
        .feature-box {
            background: white;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            text-align: center;
        }
    </style>
""", unsafe_allow_html=True)


# --- HERO SECTION ---
st.markdown("<p class='title'>🩺 Prognosis</p>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Smarter Symptom Checker. Faster Health Insights.</p>", unsafe_allow_html=True)

st.image("https://cdn-icons-png.flaticon.com/512/2966/2966485.png", width=200)  # Health illustration

st.write("")
st.markdown("<div style='text-align:center;'>", unsafe_allow_html=True)
st.button("🚀 Get Started", type="primary")
st.markdown("</div>", unsafe_allow_html=True)


# --- WHY CHOOSE PROGNOSIS ---
st.markdown("<p class='section-title'>🚀 Why Choose Prognosis?</p>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("<div class='feature-box'>🤖<br><b>AI-Powered Predictions</b><br>Instant, reliable insights.</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='feature-box'>💡<br><b>User-Friendly</b><br>Simple and intuitive interface.</div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='feature-box'>📚<br><b>Comprehensive</b><br>Wide coverage of diseases.</div>", unsafe_allow_html=True)

with col4:
    st.markdown("<div class='feature-box'>🔒<br><b>Secure</b><br>Your health data stays private.</div>", unsafe_allow_html=True)


# --- HOW IT WORKS ---
st.markdown("<p class='section-title'>🩺 How It Works</p>", unsafe_allow_html=True)

steps = [
    "✅ Select your symptoms from a smart list.",
    "✅ Get instant AI-powered health predictions.",
    "✅ Explore disease details & precautions.",
    "✅ Follow guidance on next steps."
]

for step in steps:
    st.markdown(f"- {step}")


# --- WHO CAN USE ---
st.markdown("<p class='section-title'>🌐 Who Can Use Prognosis?</p>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("👨‍👩‍👧 Families – Stay informed about loved ones’ health.")
    st.markdown("🧑 Individuals – Quickly check your health concerns.")

with col2:
    st.markdown("🎓 Students – Learn medical knowledge interactively.")
    st.markdown("👩‍⚕️ Healthcare Providers – Use as a supportive tool.")

# --- DISCLAIMER ---
st.markdown("<p class='section-title'>⚠️ Disclaimer</p>", unsafe_allow_html=True)
st.info("Prognosis is **not a substitute for professional medical advice**. Always consult a doctor for serious or persistent health concerns.")

# --- FOOTER ---
st.markdown("---")
st.markdown("🔬 Built with ❤️ using AI and Streamlit | © 2025 Prognosis")


