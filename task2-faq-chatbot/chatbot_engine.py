"""
FAQ Chatbot — Core Engine
---------------------------
Implements the full task brief using real NLP libraries:

  - Collect FAQs (faq_data.py)
  - Preprocess the text using NLTK (tokenize, lowercase, remove stopwords, lemmatize)
  - Match user questions to the most similar FAQ using TF-IDF + cosine similarity
  - Return the best matching answer

This module contains only the matching logic. See chatbot_cli.py for the
command-line chat interface that uses it.
"""

import string
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faq_data import FAQS

# Ensure required NLTK resources are available (safe to call repeatedly).
for resource in ["punkt", "punkt_tab", "stopwords", "wordnet"]:
    try:
        nltk.data.find(
            f"tokenizers/{resource}" if "punkt" in resource else f"corpora/{resource}"
        )
    except LookupError:
        nltk.download(resource, quiet=True)

STOP_WORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()


def preprocess(text: str) -> str:
    """
    Cleans and normalizes text for matching:
      1. Lowercase
      2. Tokenize (NLTK word_tokenize)
      3. Remove punctuation and stopwords
      4. Lemmatize each remaining token (e.g. "shipping" -> "ship")
    Returns a single space-joined string ready for TF-IDF vectorization.
    """
    text = text.lower()
    tokens = word_tokenize(text)
    cleaned = []
    for token in tokens:
        if token in string.punctuation:
            continue
        if token in STOP_WORDS:
            continue
        if not token.isalpha():
            continue
        lemma = LEMMATIZER.lemmatize(token)
        cleaned.append(lemma)
    return " ".join(cleaned)


class FAQChatbot:
    """
    Matches a free-text user question against a fixed FAQ knowledge base
    using TF-IDF vectorization and cosine similarity — the standard
    classical-NLP approach for intent/FAQ matching.
    """

    def __init__(self, faqs=None, confidence_threshold: float = 0.25):
        self.faqs = faqs if faqs is not None else FAQS
        self.confidence_threshold = confidence_threshold

        # Build a flat list of (faq_index, processed_text) for every phrasing
        # we know -- the canonical question plus any paraphrased variants.
        # This gives the vectorizer more surface area to match against than
        # a single sentence per FAQ would, while keeping the FAQ-to-answer
        # mapping intact via _variant_faq_index.
        self._variant_faq_index = []
        processed_variants = []
        for idx, item in enumerate(self.faqs):
            phrasings = [item["question"]] + item.get("variants", [])
            for phrasing in phrasings:
                processed_variants.append(preprocess(phrasing))
                self._variant_faq_index.append(idx)

        self.vectorizer = TfidfVectorizer()
        self._faq_matrix = self.vectorizer.fit_transform(processed_variants)

    def get_response(self, user_input: str):
        """
        Returns a dict: {answer, matched_question, confidence}
        confidence is the cosine similarity score (0 to 1) of the best match.
        If no FAQ scores above the confidence_threshold, answer falls back
        to a clarification message and matched_question is None.
        """
        processed_input = preprocess(user_input)

        if not processed_input.strip():
            return {
                "answer": "Could you rephrase that? I didn't catch any keywords I recognize.",
                "matched_question": None,
                "confidence": 0.0,
            }

        user_vector = self.vectorizer.transform([processed_input])
        similarities = cosine_similarity(user_vector, self._faq_matrix)[0]

        best_variant_idx = similarities.argmax()
        best_score = similarities[best_variant_idx]
        best_faq_idx = self._variant_faq_index[best_variant_idx]

        if best_score >= self.confidence_threshold:
            return {
                "answer": self.faqs[best_faq_idx]["answer"],
                "matched_question": self.faqs[best_faq_idx]["question"],
                "confidence": round(float(best_score), 3),
            }
        else:
            return {
                "answer": (
                    "I'm not confident I have the right answer for that. "
                    "Could you try rephrasing, or ask about shipping, returns, "
                    "payments, or order tracking?"
                ),
                "matched_question": None,
                "confidence": round(float(best_score), 3),
            }

    def list_faqs(self):
        """Returns all known questions, useful for a help/menu command."""
        return [item["question"] for item in self.faqs]


if __name__ == "__main__":
    # Quick smoke test when running this file directly.
    bot = FAQChatbot()
    test_queries = [
        "when will my package arrive",
        "can I get my money back",
        "is it safe to pay with my card here",
        "what's the weather like today",
    ]
    for q in test_queries:
        result = bot.get_response(q)
        print(f"\nUser: {q}")
        print(f"Bot ({result['confidence']}): {result['answer']}")
        if result["matched_question"]:
            print(f"  [matched FAQ: \"{result['matched_question']}\"]")
