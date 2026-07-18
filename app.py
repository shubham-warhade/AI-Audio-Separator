import streamlit as st

st.set_page_config(
    page_title="AI Audio Studio",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 AI Audio Studio")

st.markdown("""
Welcome to **AI Audio Studio**.

This application uses Artificial Intelligence to:

- 🎤 Separate Vocals
- 🎼 Extract Instrumentals
- 🎙 Convert Speech to Text
- 🌍 Translate Audio
- 📊 Visualize Waveforms
- 📈 Generate Spectrograms
- 📜 Maintain Processing History

Use the navigation menu on the left to explore the features.
""")

st.success("✅ AI Audio Studio is ready.")