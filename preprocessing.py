"""
preprocessing.py
Data cleaning: strip HTML tags, remove punctuation, lowercase,
remove stopwords, tokenize.
"""

import re
import string

# Small built-in stopword list (avoids needing nltk.download() network calls)
STOPWORDS = {
    "a", "an", "the", "and", "or", "but", "if", "then", "else", "for",
    "to", "of", "in", "on", "at", "by", "with", "from", "as", "is", "are",
    "was", "were", "be", "been", "being", "this", "that", "these", "those",
    "it", "its", "i", "you", "your", "we", "our", "they", "he", "she",
    "his", "her", "them", "will", "would", "can", "could", "should",
    "do", "does", "did", "has", "have", "had", "not", "no", "so", "just",
    "up", "out", "about", "into", "over", "again", "here", "there",
}

HTML_TAG_RE = re.compile(r"<[^>]+>")
URL_RE = re.compile(r"http\S+|www\.\S+")
NON_ALPHA_RE = re.compile(r"[^a-z\s]")


def strip_html(text: str) -> str:
    return HTML_TAG_RE.sub(" ", text)


def remove_urls(text: str) -> str:
    """URLs are kept as metadata features separately; strip from body text
    so the classifier isn't just memorizing specific domains in the BoW."""
    return URL_RE.sub(" URLTOKEN ", text)


def remove_punctuation(text: str) -> str:
    return text.translate(str.maketrans("", "", string.punctuation))


def tokenize(text: str) -> list:
    return text.split()


def remove_stopwords(tokens: list) -> list:
    return [t for t in tokens if t not in STOPWORDS and len(t) > 1]


def clean_text(raw_text: str) -> str:
    """Full cleaning pipeline: HTML -> URL token -> lowercase ->
    punctuation removal -> tokenize -> stopword removal -> rejoin."""
    text = strip_html(raw_text)
    text = remove_urls(text)
    text = text.lower()
    text = remove_punctuation(text)
    tokens = tokenize(text)
    tokens = remove_stopwords(tokens)
    return " ".join(tokens)


if __name__ == "__main__":
    sample = ("<p>URGENT: Verify your account now!!! Click here: "
               "http://secure-paypa1.com/verify</p>")
    print("Raw:  ", sample)
    print("Clean:", clean_text(sample))
