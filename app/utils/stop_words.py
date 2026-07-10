STOP_WORDS = {

    "a",
    "an",
    "the",

    "and",
    "or",
    "but",

    "of",
    "to",
    "in",
    "on",
    "at",
    "for",
    "from",
    "with",
    "by",

    "is",
    "am",
    "are",
    "was",
    "were",
    "be",
    "been",
    "being",

    "has",
    "have",
    "had",

    "do",
    "does",
    "did",

    "will",
    "would",
    "shall",
    "should",
    "can",
    "could",
    "may",
    "might",

    "i",
    "me",
    "my",
    "mine",

    "we",
    "us",
    "our",
    "ours",

    "you",
    "your",
    "yours",

    "he",
    "him",
    "his",

    "she",
    "her",
    "hers",

    "they",
    "them",
    "their",
    "theirs",

    "it",
    "its",

    "this",
    "that",
    "these",
    "those"
}

def remove_stop_words(text: str) -> str:

    words = [
        word
        for word in text.split()
        if word.lower() not in STOP_WORDS
    ]

    return " ".join(words)