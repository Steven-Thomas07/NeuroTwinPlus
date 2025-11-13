import streamlit as st, pyttsx3
from brain.renderer import render_brain
from assistant.chatbot import mindmate_chat
from vision.emotion_detector import capture_emotion

def run_dashboard(twin):
    st.set_page_config(page_title="NeuroTwin+", layout="wide")
    st.title("🧠 NeuroTwin+ | Intelligent Brain Digital Twin")

    if st.button("🧩 Detect Emotion via Webcam"):
        emo = capture_emotion()
        st.write(f"Detected Emotion: **{emo}**")

    risk = twin.predict_depression()
    col1, col2 = st.columns([1,2])
    with col1:
        st.metric("Depression Risk", f"{risk}%")
        if risk > 70:
            st.error("CRISIS ALERT: Immediate care recommended")
            if st.button("Play Alert"):
                pyttsx3.init().say("Crisis detected. Please seek help.")
                pyttsx3.init().runAndWait()
        user_msg = st.text_input("Chat with MindMate:")
        if user_msg:
            st.info(mindmate_chat(user_msg))

    with col2:
        st.plotly_chart(render_brain(risk), use_container_width=True)

    st.subheader("Mood Forecast & Clusters")
    st.line_chart(twin.df['stress'])
    st.bar_chart(twin.df['cluster'])
