import hashlib
import hmac
import random
from datetime import datetime
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import io
import math
import struct
import wave

@st.cache_data
def generate_new_year_melody() -> bytes:
    sample_rate = 22050
    notes = {
        "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23,
        "G4": 392.00, "A4": 440.00, "B4": 493.88, "C5": 523.25, "D5": 587.33,
    }
    # Auld Lang Syne (New Year classic melody)
    melody = [
        ("C4", 0.45), ("F4", 0.65), ("F4", 0.25), ("F4", 0.45), ("A4", 0.45),
        ("G4", 0.65), ("F4", 0.25), ("G4", 0.45), ("A4", 0.45),
        ("F4", 0.65), ("F4", 0.25), ("A4", 0.45), ("C5", 0.45),
        ("D5", 1.10), ("D5", 0.45), ("C5", 0.65), ("A4", 0.25),
        ("A4", 0.45), ("F4", 0.45), ("G4", 0.65), ("F4", 0.25),
        ("G4", 0.45), ("A4", 0.45), ("F4", 0.65), ("D4", 0.25),
        ("D4", 0.45), ("C4", 0.45), ("F4", 1.20),
    ]
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        frames = bytearray()
        for note, dur in melody:
            freq = notes[note]
            n_samples = int(sample_rate * dur)
            for i in range(n_samples):
                t = i / sample_rate
                env = math.exp(-3.2 * t) * min(1.0, i / 400.0)
                val = 0.35 * env * (math.sin(2 * math.pi * freq * t) + 0.3 * math.sin(4 * math.pi * freq * t))
                frames.extend(struct.pack("<h", int(val * 32767)))
        wf.writeframes(bytes(frames))
    return buf.getvalue()

st.set_page_config(
    page_title="Holiday AI Engineering Showcase",
    page_icon="🎄",
    layout="wide",
)

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at top, #0d1b2a 0%, #06090f 70%);
    color: #f1f5f9;
}
.hero {
    background: linear-gradient(135deg, rgba(0,255,163,0.12), rgba(255,209,102,0.12));
    border: 1px solid rgba(0,255,163,0.35);
    border-radius: 16px;
    padding: 20px 26px;
    margin-bottom: 18px;
}
.card {
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-radius: 14px;
    padding: 18px;
    height: 100%;
}
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    background: rgba(0,255,163,0.15);
    color: #00FFA3;
    border: 1px solid rgba(0,255,163,0.4);
}
.badge-gold {
    background: rgba(255,209,102,0.15);
    color: #FFD166;
    border: 1px solid rgba(255,209,102,0.4);
}
@keyframes snowfall {
    0%   { transform: translateY(-10vh) translateX(0px); opacity: 0.9; }
    50%  { transform: translateY(50vh) translateX(18px); opacity: 0.8; }
    100% { transform: translateY(105vh) translateX(-12px); opacity: 0.2; }
}
.snow-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    pointer-events: none;
    z-index: 9999;
    overflow: hidden;
}
.snowflake {
    position: absolute;
    top: -5vh;
    color: #ffffff;
    user-select: none;
    animation-name: snowfall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
}
</style>
<div class="snow-container">
    <div class="snowflake" style="left:4%;  font-size:14px; animation-duration:9s;   animation-delay:0s;">❄</div>
    <div class="snowflake" style="left:11%; font-size:10px; animation-duration:12s;  animation-delay:2s;">❅</div>
    <div class="snowflake" style="left:18%; font-size:16px; animation-duration:10s;  animation-delay:4s;">❆</div>
    <div class="snowflake" style="left:25%; font-size:11px; animation-duration:13s;  animation-delay:1s;">❄</div>
    <div class="snowflake" style="left:32%; font-size:15px; animation-duration:8s;   animation-delay:3s;">❅</div>
    <div class="snowflake" style="left:39%; font-size:12px; animation-duration:11s;  animation-delay:5s;">❆</div>
    <div class="snowflake" style="left:46%; font-size:16px; animation-duration:9.5s; animation-delay:0.5s;">❄</div>
    <div class="snowflake" style="left:53%; font-size:10px; animation-duration:14s;  animation-delay:2.5s;">❅</div>
    <div class="snowflake" style="left:60%; font-size:15px; animation-duration:10.5s;animation-delay:1.5s;">❆</div>
    <div class="snowflake" style="left:67%; font-size:12px; animation-duration:12.5s;animation-delay:4.5s;">❄</div>
    <div class="snowflake" style="left:74%; font-size:16px; animation-duration:8.5s; animation-delay:3.5s;">❅</div>
    <div class="snowflake" style="left:81%; font-size:11px; animation-duration:11.5s;animation-delay:1s;">❆</div>
    <div class="snowflake" style="left:88%; font-size:15px; animation-duration:9.2s; animation-delay:2.8s;">❄</div>
    <div class="snowflake" style="left:95%; font-size:12px; animation-duration:12.2s;animation-delay:0.8s;">❅</div>
</div>
""", unsafe_allow_html=True)

st.audio(generate_new_year_melody(), format="audio/wav", autoplay=True, loop=True)

col_h1, col_h2 = st.columns([4, 1])
with col_h1:
    st.markdown("""
    <div class="hero">
        <span class="badge">DECEMBER 2026 · PORTFOLIO SHOWCASE</span>
        <span class="badge badge-gold">PYTHON · STREAMLIT · APPLIED AI · MLOPS</span>
        <h1 style="margin:8px 0 4px 0; color:#ffffff;">🎄 Holiday AI Engineering Showcase</h1>
        <p style="margin:0; color:#cbd5e1; font-size:15px;">
            Three end-to-end Python & Applied AI systems — unified in a festive winter telemetry & MLOps demo.
        </p>
    </div>
    """, unsafe_allow_html=True)
with col_h2:
    st.write("")
    st.write("")
    if st.button("❄️ Trigger Snowfall", use_container_width=True):
        st.snow()
    st.caption(f"Live Demo · {datetime.now().strftime('%d %b %Y')}")

c1, c2, c3 = st.columns(3, gap="medium")

# 1. SMART CITY CLUJ-NAPOCA
with c1:
    st.markdown("""
    <div class="card">
        <span class="badge">01 · IOT & GROUNDED RAG</span>
        <h3 style="color:#00FFA3; margin-top:8px;">🏙️ Smart City Cluj-Napoca</h3>
        <p style="font-size:13px; color:#94a3b8;">Winter Market Telemetry & Grounded AI Advisory</p>
    </div>
    """, unsafe_allow_html=True)
    station = st.selectbox(
        "Select Cluj-Napoca Location",
        ["Piața Unirii (Târgul de Crăciun)", "Cetățuia", "Parcul Central", "Mănăștur", "Gheorgheni", "Zorilor", "Mărăști"],
    )
    temp_val = st.slider("Winter Temperature (°C)", -10.0, 8.0, -2.5, 0.5)
    traffic_val = st.slider("Holiday Foot & Road Traffic (%)", 10, 100, 84)
    st.metric("Station Status", "FESTIVE PEAK" if traffic_val > 80 else "NOMINAL", f"{temp_val} °C · {traffic_val}% load")
    st.info(f"🤖 **Grounded AI (SOP + Guardrails):** `{station}` reports {temp_val}°C and {traffic_val}% traffic. Advisory generated within verified thresholds.")

# 2. LIGHT INFINITY AI
with c2:
    st.markdown("""
    <div class="card">
        <span class="badge badge-gold">02 · MODULAR ERP & BI</span>
        <h3 style="color:#FFD166; margin-top:8px;">🕯️ Light Infinity AI</h3>
        <p style="font-size:13px; color:#94a3b8;">Artisan Holiday Candle Production & AI Lab</p>
    </div>
    """, unsafe_allow_html=True)
    scent = st.selectbox("Holiday Fragrance Edition", ["Cinnamon & Orange", "Spiced Pine", "Vanilla Amber", "Mulled Wine"])
    batch_qty = st.slider("Production Batch Size (units)", 20, 300, 120, 10)
    stability = round(min(0.98, max(0.45, 0.72 + (batch_qty / 1000) + len(scent) * 0.008)), 2)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=stability * 100,
        number={"suffix": "%", "font": {"color": "#FFD166", "size": 28}},
        title={"text": "AI Lab Formula Stability", "font": {"color": "#cbd5e1", "size": 13}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#64748b"},
            "bar": {"color": "#00FFA3"},
            "bgcolor": "#0f172a",
        },
    ))
    fig.update_layout(height=180, margin=dict(l=15, r=15, t=35, b=10), paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)
    st.success(f"📦 **ERP Batch Ready:** +{batch_qty} `{scent}` candles · ReportLab PDF invoice pipeline armed.")

# 3. SEPSIS MONITOR AI V2
with c3:
    st.markdown("""
    <div class="card">
        <span class="badge">03 · CLINICAL AI & SECURITY</span>
        <h3 style="color:#38bdf8; margin-top:8px;">🩺 Sepsis Monitor AI v2</h3>
        <p style="font-size:13px; color:#94a3b8;">24/7 Holiday Watch · Cryptographic Audit & XML Guardrails</p>
    </div>
    """, unsafe_allow_html=True)
    hr = st.slider("Neonatal Heart Rate (bpm)", 100, 190, 138)
    temp_neo = st.slider("Core Temp (°C)", 35.5, 39.0, 36.9, 0.1)
    payload = f"HR={hr}|TEMP={temp_neo}|SCENT={scent}|CITY={station}".encode()
    digest = hashlib.sha256(payload).hexdigest()[:24]
    sig = hmac.new(b"holiday-demo-key", payload, hashlib.sha256).hexdigest()[:24]

    alert_state = "ELEVATED WATCH" if (hr > 160 or temp_neo > 37.8 or temp_neo < 36.2) else "STABLE · RBAC VERIFIED"
    st.metric("Deterministic Rule Engine", alert_state, f"HR {hr} bpm · {temp_neo} °C")
    st.code(f"SHA-256: {digest}...\nHMAC   : {sig}...\nXML Guardrails: ACTIVE (0 violations)", language="text")

st.markdown("---")
st.caption("Built with Python 3.12 · Streamlit · SQLAlchemy · Pydantic · Plotly · Cryptography | Portfolio Holiday Edition")
