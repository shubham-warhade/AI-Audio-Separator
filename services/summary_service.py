from transformers import pipeline


class SummaryService:

    def __init__(self):
        self.summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn"
        )

    def summarize(self, text):

        if len(text.strip()) < 50:
            return text

        summary = self.summarizer(
            text,
            max_length=100,
            min_length=30,
            do_sample=False
        )

        return summary[0]["summary_text"]