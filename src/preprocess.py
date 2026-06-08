import re


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s.]", "", text)
    return text


def split_sentences(text):
    return [s.strip() for s in text.split(".") if s.strip()]


def tokenize(text):
    return text.split()