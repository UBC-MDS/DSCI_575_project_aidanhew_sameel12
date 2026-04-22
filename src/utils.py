# src/utils.py
"""
Shared utilities for corpus loading, text preprocessing, and tokenization.
Used by both BM25 and semantic retrieval modules.
"""

import re
import string
import pandas as pd
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

# ---------------------------------------------------------------------------
# Stop words — a minimal English set sufficient for musical instrument queries.
# We keep it small intentionally: removing too many words can hurt recall on
# specific queries like "what is a good guitar for beginners".
# ---------------------------------------------------------------------------
STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "is", "it", "its", "this", "that", "was",
    "are", "be", "been", "has", "have", "had", "not", "as", "so", "if",
    "my", "i", "me", "we", "our", "you", "your", "they", "their", "what",
    "which", "who", "will", "can", "do", "did", "just", "very", "also",
    "more", "get", "got", "use", "used", "one", "two", "all", "no", "up"
}

PUNCT_RE = re.compile(r"[^\w\s]")  # matches anything that isn't word char or whitespace


# ---------------------------------------------------------------------------
# Document dataclass — one per row in the corpus
# ---------------------------------------------------------------------------
@dataclass
class Document:
    doc_id: int
    document: str          # full retrieval text (title + review_title + review_text)
    product_title: str
    review_text: str
    rating: float
    average_rating: float
    price: str             # stored as string so "N/A" is valid
    tokens: List[str] = field(default_factory=list)  # pre-computed BM25 tokens


# ---------------------------------------------------------------------------
# Text preprocessing
# ---------------------------------------------------------------------------
def clean_text(text: str) -> str:
    """Lowercase, remove punctuation, collapse whitespace."""
    text = text.lower()
    text = PUNCT_RE.sub(" ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def tokenize(text: str, remove_stopwords: bool = True) -> List[str]:
    """
    Clean and split text into tokens.

    Args:
        text: raw input string
        remove_stopwords: if True, filter out words in STOP_WORDS

    Returns:
        list of lowercase token strings

    We use whitespace tokenization after cleaning — simple and effective for
    BM25, which only needs tokens to match query terms. Stopword removal
    reduces index noise without meaningfully hurting recall for music queries.
    """
    tokens = clean_text(text).split()
    if remove_stopwords:
        tokens = [t for t in tokens if t not in STOP_WORDS]
    return tokens


# ---------------------------------------------------------------------------
# Corpus loading
# ---------------------------------------------------------------------------
def load_corpus(corpus_path: Path) -> pd.DataFrame:
    """Load the processed corpus parquet and fill known missing values."""
    df = pd.read_parquet(corpus_path)
    df["price"] = df["price"].fillna("N/A").astype(str)
    df["average_rating"] = df["average_rating"].fillna(0.0)
    df["rating"] = df["rating"].fillna(0.0)
    return df.reset_index(drop=True)


def build_documents(df: pd.DataFrame) -> List[Document]:
    """
    Convert corpus DataFrame into a list of Document objects.
    doc_id is simply the row index — used to look up metadata after retrieval.
    """
    has_tokens = "tokens" in df.columns
    return [
        Document(
            doc_id=i,
            document=row["document"],
            product_title=row["product_title"],
            review_text=row["review_text"],
            rating=float(row["rating"]),
            average_rating=float(row["average_rating"]),
            price=str(row["price"]),
            tokens=list(row["tokens"]) if has_tokens else [],
        )
        for i, row in enumerate(df.to_dict("records"))
    ]


def build_corpus_and_tokens(
    docs: List[Document],
) -> Tuple[List[str], List[List[str]]]:
    """
    Build the two representations needed for retrieval:
      - corpus:           list of raw document strings (for embedding)
      - tokenized_corpus: list of token lists (for BM25)

    Returns:
        (corpus, tokenized_corpus)
    """
    corpus = [d.document for d in docs]
    tokenized_corpus = [d.tokens if d.tokens else tokenize(d.document) for d in docs]
    return corpus, tokenized_corpus