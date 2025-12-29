import streamlit as st
import math
import base64

# 1. පිටුවේ මූලික සැකසුම්
st.set_page_config(page_title="Magic Math - CM Edition", layout="wide")

# 2. CSS - පෙනුම ලස්සන කිරීමට
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    h1 { color: #d32f2f; text-align: center; font-family: 'Arial'; border-bottom: 2px solid #d32f2f; padding-bottom: 10px; }
    .stNumberInput { border-radius: 10px; }
    .result-card {
        background: #1e88e5;
        color: white; padding: 20px; border-radius: 15px; text-align: center;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        margin-top: 20px;
    }
    .download-btn {
        display: inline-block;
        padding: 10px 20px;
        background-color: #28a745;
        color: white !important;
        text-decoration: none;
        border-radius: 5px;
        font-weight: bold;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📏 සෙන්ටිමීටර (cm) මිනුම් මැදිරිය")

# සෙන්ටිමීටර පිකසල් වලට හැරවීමේ අගය (1cm ≈ 37.8px)
CM_TO_PX = 37.8

col1, col2 = st.columns([1, 2])

with col1:
    st.header("⚙️ මිනුම් ලබා දෙන්න")
    shape = st.selectbox("හැඩතලයක් තෝරන්න:", ["සෘජුකෝණාස්‍රය", "වෘත්තය", "ත්‍රිකෝණය"])
    shape_color = st.color_picker("පාට තෝරන්න:", "#ff9800")

    area = 0
    svg_content = ""

    if shape == "සෘජුකෝණාස්‍රය":
        w_cm = st.number_input("පළල (Width) cm වලින්:", 1.0, 15.0, 10.0, step=0.1)
        h_cm = st.number_input("දිග (Height) cm වලින්:", 1.0, 15.0, 5.0, step=0.1)
        w_px = w_cm * CM_TO_PX
        h_px = h_cm * CM_TO_PX
        area = round(w_cm * h_cm, 2)
        svg_content = f"""
            <rect x="50" y="70" width="{w_px}" height="{h_px}" fill="{shape_color}" stroke="#333" stroke-width="2" rx="5" />
            <text x="{50 + w_px/2 - 20}" y="60" fill="red" font-weight="bold" font-family="Arial">{w_cm} cm</text>
            <text x="15" y="{70 + h_px/2}" fill="red" font-weight="bold" font-family="Arial" transform="rotate(-90, 35, {70 + h_px/2})">{h_cm} cm</text>
        """

    elif shape == "වෘත්තය":
        r_cm = st.number_input("අරය (Radius) cm වලින්:", 0.5, 7.5, 3.0, step=0.1)
        r_px = r_cm * CM_TO_PX
        area = round(math.pi * r_cm * r_cm, 2)
        svg_content = f"""
            <circle cx="{r_px + 70}" cy="{r_px + 70}" r="{r_px}" fill="{shape_color}" stroke="#333" stroke-width="2" />
            <line x1="70" y1="{r_px + 70}" x2="{r_px + 70}" y2="{r_px + 70}" stroke="red" stroke-width="2" stroke-dasharray="4" />
            <text x="{70 + r_px/2 - 20}" y="{r_px + 65}" fill="red" font-weight="bold" font-family="Arial">{r_cm} cm</text>
        """

    elif shape == "ත්‍රිකෝණය":
        b_cm = st.number_input("පදනම (Base) cm වලින්:", 1.0, 15.0, 8.0, step=0.1)
        h_cm = st.number_input("උස (Height) cm වලින්:", 1.0, 15.0, 6.0, step=0.1)
        b_px = b_cm * CM_TO_PX
        h_px = h_cm * CM_TO_PX
        area = round(0.5 * b_cm * h_cm, 2)
        svg_content = f"""
            <polygon points="70,{h_px+70} {b_px+70},{h_px+70} {b_px/2+70},70" fill="{shape_color}" stroke="#333" stroke-width="2" />
            <text x="{70 + b_px/2 - 20}" y="{h_px + 95}" fill="red" font-weight="bold" font-family="Arial">{b_cm} cm</text>
        """

    st.markdown(f"""
        <div class="result-card">
            <h3 style="margin:0;">ගණනය කළ වර්ගඵලය</h3>
            <p style="font-size: 32px; margin:10px 0;"><b>{area} cm²</b></p>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.header("🖼️ දෘශ්‍ය නිරූපණය")
    
    # සම්පූර්ණ SVG එක සැකසීම
    full_svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600">{svg_content}</svg>'
    
    svg_display = f"""
    <div style="background: white; padding: 40px; border-radius: 20px; border: 2px solid #ddd; display: flex; flex-direction: column; align-items: center; min-height: 500px;">
        {full_svg}
    </div>
    """
    st.markdown(svg_display, unsafe_allow_html=True)
    
    # Download Button එක සැකසීම
    b64 = base64.b64encode(full_svg.encode()).decode()
    href = f'<a href="data:image/svg+xml;base64,{b64}" download="my_drawing.svg" class="download-btn">📥 Download Drawing as SVG</a>'
    st.markdown(href, unsafe_allow_html=True)

st.write("---")
st.info("ඉහත මිනුම් වෙනස් කරන විට රූපය සහ වර්ගඵලය ස්වයංක්‍රීයව වෙනස් වේ. අවසානයේදී ඔබට එය පින්තූරයක් ලෙස Download කළ හැක.")
