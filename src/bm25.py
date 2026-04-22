import pickle
from pathlib import Path
from typing import List

from rank_bm25 import BM25Okapi

from utils import Document, build_corpus_and_tokens, tokenize


_ROOT = Path(__file__).resolve().parent.parent
BM25_INDEX_PATH = _ROOT / 'data/processed/bm25_index.pkl'


def build_bm25_index(docs: List[Document]) -> BM25Okapi:
    """Build a BM25Okapi index from a list of Documents"""
    _, tokenized_corpus = build_corpus_and_tokens(docs)
    return BM25Okapi(tokenized_corpus)


def save_bm25_index(bm25: BM25Okapi) -> None:
    """Persist the BM25 index to disk with pickle"""
    BM25_INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(BM25_INDEX_PATH, 'wb') as f:
        pickle.dump(bm25, f)


def load_bm25_index() -> BM25Okapi:
    """Load a previously saved BM25 index from disk"""
    with open(BM25_INDEX_PATH, 'rb') as f:
        return pickle.load(f)


def bm25_search(
    query: str,
    bm25: BM25Okapi,
    docs: List[Document],
    top_k: int = 5,
) -> List[dict]:
    """
    Retrieve the top-k documents for a query using BM25 keyword matching.

    The query is tokenized with the same pipeline used to build the index,
    ensuring consistent term matching.
    """
    tokenized_query = tokenize(query)
    scores = bm25.get_scores(tokenized_query)
    ranked_idx = sorted(range(len(scores)), key = lambda i: scores[i], reverse = True)[:top_k]
    return [
        {
            'title': docs[i].product_title,
            'text': docs[i].review_text,
            'rating': docs[i].rating,
            'score': float(scores[i]),
        }
        for i in ranked_idx
    ]

if __name__ == '__main__':
    from utils import load_corpus, build_documents

    CORPUS_PATH = Path(__file__).resolve().parent.parent / 'data/processed/corpus.parquet'

    df = load_corpus(CORPUS_PATH)

    if 'tokens' not in df.columns:
        print('Pre-computing tokens and updating corpus.parquet...')
        df['tokens'] = df['document'].apply(tokenize)
        df.to_parquet(CORPUS_PATH, index=False)
        print('Tokens saved to corpus.parquet.')

    docs = build_documents(df)

    print('Building BM25 index...')
    bm25 = build_bm25_index(docs)
    save_bm25_index(bm25)
    print('BM25 index saved.')