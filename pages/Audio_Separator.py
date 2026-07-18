import sys
import time

from services.separator import AudioSeparator
from services.file_service import FileService
from services.audio_service import AudioService
from services.metadata_service import MetadataService
from services.visualization_service import VisualizationService
from services.history_service import HistoryService
from services.waveform_service import WaveformService
from services.whisper_service import WhisperService
from services.analytics_service import AnalyticsService
from services.report_service import ReportService





import streamlit as st
from services.separator import AudioSeparator
from services.file_service import FileService

st.write("Python Executable:", sys.executable)


separator = AudioSeparator()

file_service = FileService()

metadata_service = MetadataService()

audio_service = AudioService()

visualization_service = VisualizationService()

history_service = HistoryService()

waveform_service = WaveformService()

whisper_service = WhisperService()

analytics_service = AnalyticsService()

report_service = ReportService()






# -------------------------------
# Configure the webpage
# -------------------------------
st.set_page_config(
    page_title="AI Audio Separator",
    page_icon="🎵",
    layout="wide"
)

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("🎵 AI Audio Separator")

st.sidebar.info(
    """
    ### AI Audio Separator

    ✔ Separate Vocals

    ✔ Separate Instrumental

    ✔ Download Results

    ✔ Powered by Demucs AI
    """
)

# -------------------------------
# Title
# -------------------------------
st.title("🎵 AI Audio Separator")

st.write("Separate vocals and background music using AI.")

# -------------------------------
# File Upload
# -------------------------------
uploaded_file = st.file_uploader(
    "📂 Upload an Audio File",
    type=["mp3", "wav"]
)

# -------------------------------
# Check if a file is uploaded
# -------------------------------
if uploaded_file is not None:

    st.success("✅ File uploaded successfully!")

    from pathlib import Path

    upload_folder = Path("uploads")
    upload_folder.mkdir(exist_ok=True)

    file_path = upload_folder / uploaded_file.name

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    metadata = metadata_service.get_metadata(file_path)
    col1, col2 = st.columns(2)

    with col1:
        st.write("### File Details")
        st.write(f"**Name:** {uploaded_file.name}")
        st.write(f"**Type:** {uploaded_file.type}")
        st.write(f"**Size:** {round(uploaded_file.size / (1024*1024),2)} MB")

    with col2:
        st.write("### Audio Preview")
        st.audio(uploaded_file)

    st.divider()

    if st.button("🎵 Separate Audio"):
        start = time.time()

        progress = st.progress(0)

        status = st.empty()

        status.text("🎵 Separating audio...")

        progress.progress(20)

        success = separator.separate(str(file_path))

        progress.progress(50)

        status.text("🎤 Generating transcript...")

        progress.progress(70)

        status.text("📊 Generating analytics...")

        progress.progress(90)

        status.text("📄 Finalizing report...")

        progress.progress(100)

        status.text("✅ Completed")

        end = time.time()
        processing_time = round(end - start, 2)

        if success:
            history_service.save(
                uploaded_file.name,
                processing_time
            )
            st.info(f"⏱ Processing Time : {processing_time} seconds")
            st.success("✅ Audio separated successfully!")
            st.subheader("📄 File Information")

            info1, info2 = st.columns(2)

            with info1:
                st.write("**File Name:**", metadata["Filename"])
                st.write("**Duration:**", metadata["Duration (sec)"], "seconds")
                st.write("**Sample Rate:**", metadata["Sample Rate"], "Hz")

            with info2:
                st.write("**Channels:**", metadata["Channels"])
                st.write("**File Size:**", metadata["File Size (MB)"], "MB")
                st.write("**AI Model:** htdemucs")
                st.write("**Status:** Completed ✅")


            latest = file_service.get_latest_output()
            waveform = visualization_service.create_waveform(file_path)
            instrumental = audio_service.create_instrumental(latest)

            if latest:
                vocals = latest / "vocals.wav"
                instrumental = latest / "instrumental.wav"

                transcript = whisper_service.transcribe(str(vocals))

                analytics = analytics_service.analyze(str(vocals))

                report = report_service.generate_report(
                    metadata,
                    analytics,
                    transcript
                )



                col1, col2 = st.columns(2)

                with col1:
                    with st.expander("🎤 Vocals", expanded=True):
                        st.audio(str(vocals))

                        with open(vocals, "rb") as f:
                            st.download_button(
                                "⬇ Download Vocals",
                                f,
                                file_name="vocals.wav"
                            )

                with col2:
                    with st.expander("🎼 Instrumental", expanded=True):
                        st.audio(str(instrumental))

                        with open(instrumental, "rb") as f:
                            st.download_button(
                                "⬇ Download Instrumental",
                                f,
                                file_name="instrumental.wav"
                            )

                fig = waveform_service.create_waveform(file_path)

                st.divider()

                st.subheader("📈 Interactive Audio Waveform")

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )
                st.divider()

                st.subheader("🎤 Speech to Text")

                st.text_area(
                    "Transcript",
                    transcript,
                    height=250
                )
                st.download_button(
                    label="⬇ Download Transcript",
                    data=transcript,
                    file_name="transcript.txt",
                    mime="text/plain"
                )

                st.divider()

                st.subheader("📊 Audio Analytics")

                col1, col2, col3 = st.columns(3)

                # -------------------------------
                # Original Audio
                # -------------------------------
                with col1:
                    with st.expander("🎵 Original Audio", expanded=True):
                        st.audio(uploaded_file)

                        st.write(f"**Name:** {uploaded_file.name}")

                # -------------------------------
                # Vocals
                # -------------------------------
                with col2:
                    with st.expander("🎤 Vocals", expanded=True):
                        st.audio(str(vocals))

                        with open(vocals, "rb") as f:
                            st.download_button(
                                "⬇ Download Vocals",
                                f,
                                file_name="vocals.wav"
                            )

                # -------------------------------
                # Instrumental
                # -------------------------------
                with col3:
                    with st.expander("🎼 Instrumental", expanded=True):
                        st.audio(str(instrumental))

                        with open(instrumental, "rb") as f:
                            st.download_button(
                                "⬇ Download Instrumental",
                                f,
                                file_name="instrumental.wav"
                            )


                st.divider()

                with open(report, "rb") as pdf:
                    st.download_button(
                        label="📄 Download AI Report",
                        data=pdf,
                        file_name="AI_Audio_Report.pdf",
                        mime="application/pdf"
                    )







        else:

            st.error("❌ Audio separation failed.")



