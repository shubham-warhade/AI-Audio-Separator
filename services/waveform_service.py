import librosa
import numpy as np
import plotly.graph_objects as go


class WaveformService:

    def create_waveform(self, audio_path):

        signal, sample_rate = librosa.load(audio_path, sr=None)

        # Downsample for faster rendering
        step = max(1, len(signal) // 5000)

        signal = signal[::step]

        time = np.arange(len(signal)) * step / sample_rate

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=time,
                y=signal,
                mode="lines",
                line=dict(width=1)
            )
        )

        fig.update_layout(
            title="Interactive Audio Waveform",
            xaxis_title="Time (seconds)",
            yaxis_title="Amplitude",
            template="plotly_white",
            height=400,
            hovermode="x unified"
        )

        return fig