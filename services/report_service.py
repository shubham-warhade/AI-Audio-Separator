from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from pathlib import Path


class ReportService:

    def generate_report(
        self,
        metadata,
        analytics,
        transcript
    ):

        output = Path("outputs")
        output.mkdir(exist_ok=True)

        pdf_path = output / "AI_Report.pdf"

        styles = getSampleStyleSheet()

        doc = SimpleDocTemplate(str(pdf_path))

        elements = []

        elements.append(Paragraph("<b>AI Audio Separator Report</b>", styles["Title"]))

        elements.append(Paragraph(f"<b>Filename:</b> {metadata['Filename']}", styles["BodyText"]))
        elements.append(Paragraph(f"<b>Duration:</b> {analytics['Duration']} sec", styles["BodyText"]))
        elements.append(Paragraph(f"<b>Sample Rate:</b> {analytics['Sample Rate']} Hz", styles["BodyText"]))
        elements.append(Paragraph(f"<b>Tempo:</b> {analytics['Tempo (BPM)']} BPM", styles["BodyText"]))
        elements.append(Paragraph(f"<b>Loudness:</b> {analytics['Loudness (RMS)']}", styles["BodyText"]))
        elements.append(Paragraph(f"<b>Silence:</b> {analytics['Silence (%)']}%", styles["BodyText"]))

        elements.append(Paragraph("<br/><b>Transcript</b>", styles["Heading2"]))
        elements.append(Paragraph(transcript, styles["BodyText"]))

        doc.build(elements)

        return pdf_path