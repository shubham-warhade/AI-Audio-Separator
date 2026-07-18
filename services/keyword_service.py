from keybert import KeyBERT


class KeywordService:

    def __init__(self):
        self.model = KeyBERT()

    def extract_keywords(self, text):

        if not text.strip():
            return []

        keywords = self.model.extract_keywords(
            text,
            keyphrase_ngram_range=(1, 2),
            stop_words="english",
            top_n=10
        )

        return [keyword for keyword, score in keywords]