import streamlit as st
from services.history_service import HistoryService

st.set_page_config(page_title="History", page_icon="📜")

st.title("📜 Processing History")

history_service = HistoryService()

history = history_service.get_all()

if not history:
    st.info("No processing history found.")
else:
    for item in reversed(history):
        with st.container(border=True):
            st.write(f"**🎵 File:** {item['filename']}")
            st.write(f"**⏱ Processing Time:** {item['processing_time']} sec")
            st.write(f"**📅 Date:** {item['date']}")