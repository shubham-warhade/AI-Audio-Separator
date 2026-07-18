import streamlit as st

st.set_page_config(page_title="Settings", page_icon="⚙")

st.title("⚙ Settings")

st.selectbox(
    "AI Model",
    ["htdemucs"]
)

st.selectbox(
    "Output Format",
    ["WAV", "MP3"]
)

st.checkbox("Keep uploaded files")

st.button("Save Settings")