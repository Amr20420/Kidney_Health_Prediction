import streamlit as st
import requests
import os

st.set_page_config(
    page_title="Kidney Health Prediction",
    page_icon="🩺",
    layout="wide"
)

st.title("🧬 Kidney Health Prediction System 🧠")
st.write("Educational Machine Learning Classification Demo")

st.header("Patient Information")

numeric_fields = [
    "age", "bp", "sg", "al", "su",
    "bgr", "bu", "sc", "sod", "pot",
    "hemo", "pcv", "wc", "rc"
]

categorical_options = {
    "rbc": ["normal", "abnormal"],
    "pc": ["normal", "abnormal"],
    "pcc": ["present", "notpresent"],
    "ba": ["present", "notpresent"],
    "htn": ["yes", "no"],
    "dm": ["yes", "no"],
    "cad": ["yes", "no"],
    "appet": ["good", "poor"],
    "pe": ["yes", "no"],
    "ane": ["yes", "no"]
}

data = {}
for field in numeric_fields:
    data[field] = st.number_input(
        field.upper(),
        value=None,
        placeholder="Unknown"
    )

for field, options in categorical_options.items():
    data[field] = st.selectbox(
        field.upper(),
        options=[None] + options,
        format_func=lambda x: "Unknown" if x is None else x
    )
    
if st.button("Predict"):

    api_url = st.secrets.get(
        "API_URL",
        os.getenv("API_URL", "http://127.0.0.1:8000/predict")
    )

    try:

        response = requests.post(
            api_url,
            json=data,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        st.subheader("Model Output")

        st.write("Prediction:", result["prediction"])

        st.write(
            "CKD Probability:",
            result["probability_ckd"]
        )

        st.warning(result["message"])

    except requests.RequestException as error:

        st.error(f"API Connection Error: {error}")
        
st.markdown("""

<style>

@keyframes floatCard{

0%{transform:translateY(0px);}
50%{transform:translateY(-10px);}
100%{transform:translateY(0px);}

}

@keyframes glow{

0%{box-shadow:0 0 20px rgba(56,189,248,.25);}
50%{box-shadow:0 0 45px rgba(56,189,248,.75);}
100%{box-shadow:0 0 20px rgba(56,189,248,.25);}

}

@keyframes textGlow{

0%{
text-shadow:
0 0 10px #38BDF8,
0 0 20px #2563EB;
}

50%{
text-shadow:
0 0 20px white,
0 0 45px #38BDF8,
0 0 70px #2563EB;
}

100%{
text-shadow:
0 0 10px #38BDF8,
0 0 20px #2563EB;
}

}

.credit-card{

margin-top:80px;

padding:60px;

border-radius:35px;

background:rgba(255,255,255,.08);

backdrop-filter:blur(25px);

-webkit-backdrop-filter:blur(25px);

border:1px solid rgba(255,255,255,.18);

animation:
floatCard 6s ease-in-out infinite,
glow 4s infinite;

text-align:center;

overflow:hidden;

position:relative;

}

.credit-card::before{

content:"";

position:absolute;

width:350px;

height:350px;

background:#38BDF8;

opacity:.18;

filter:blur(90px);

top:-180px;

right:-120px;

border-radius:50%;

}

.credit-card::after{

content:"";

position:absolute;

width:280px;

height:280px;

background:#2563EB;

opacity:.15;

filter:blur(80px);

bottom:-140px;

left:-120px;

border-radius:50%;

}

.name{

font-size:62px;

font-weight:900;

letter-spacing:5px;

color:white;

animation:textGlow 3s infinite;

margin-bottom:10px;

}

.role{

font-size:28px;

font-weight:600;

color:#E2E8F0;

}

.tag{

margin-top:25px;

font-size:22px;

color:white;

letter-spacing:2px;

}

.line{

width:220px;

height:4px;

margin:auto;

margin-top:20px;

margin-bottom:25px;

background:linear-gradient(90deg,#38BDF8,#2563EB,#06B6D4);

border-radius:20px;

}

.footerText{

font-size:18px;

color:#CBD5E1;

margin-top:25px;

}

</style>

<div class="credit-card">

<div style="font-size:70px;">
👨‍💻
</div>

<div style="font-size:22px;color:#94A3B8;letter-spacing:3px;">
DEVELOPED BY
</div>

<div class="line"></div>

<div class="name">
AMR MAHMOUD
</div>

<div class="role">
⚙️ Mechatronics Engineer
</div>

<div class="tag">

🤖 Artificial Intelligence • Machine Learning • Deep Learning

</div>

<div class="tag">

👁️ Computer Vision • NLP • Streamlit • Python

</div>


<div class="footer-text">
        ❤️ Crafted with Passion & Innovation ❤️
        <br><br>
        © 2026 Kidney Health Prediction AI
</div>


""", unsafe_allow_html=True)
