import numpy as np
import faiss
from pathlib import Path
from typing import List
from sentence_transformers import SentenceTransformer

from utils import Document, build_corpus_and_tokens


_ROOT = Path(__file__).resolve().parent.parent
FAISS_INDEX_PATH = _ROOT / 'data/processed/faiss_index.bin'
EMBEDDINGS_PATH  = _ROOT / 'data/processed/embeddings.npy'
MODEL_NAME = 'all-MiniLM-L6-v2'


def build_semantic_index(
    docs: List[Document],
    model: SentenceTransformer,
) -> tuple[faiss.Index, np.ndarray]:
    """Encode documents and build a FAISS flat inner-product index."""
    corpus, _ = build_corpus_and_tokens(docs)
    embeddings = model.encode(corpus, batch_size=128, show_progress_bar=True, convert_to_numpy=True).astype('float32')

    EMBEDDINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    np.save(str(EMBEDDINGS_PATH), embeddings)

    faiss.normalize_L2(embeddings)
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)
    return index, embeddings


def save_semantic_index(index: faiss.Index) -> None:
    """Persist the FAISS index to disk."""
    FAISS_INDEX_PATH.parent.mkdir(parents = True, exist_ok = True)
    try:
        faiss.write_index(index, str(FAISS_INDEX_PATH))
    except Exception as e:
        print(f"Warning: could not save FAISS binary ({e}).")
        print("Embeddings saved to embeddings.npy, index will rebuild from those on next load.")


def load_semantic_index() -> faiss.Index:
    """Load a previously saved FAISS index from disk.
    Falls back to rebuilding from embeddings.npy if the binary is missing"""
    if FAISS_INDEX_PATH.exists():
        return faiss.read_index(str(FAISS_INDEX_PATH))

    if EMBEDDINGS_PATH.exists():
        print("FAISS binary not found — rebuilding index from saved embeddings...")
        embeddings = np.load(str(EMBEDDINGS_PATH)).astype('float32')
        faiss.normalize_L2(embeddings)
        index = faiss.IndexFlatIP(embeddings.shape[1])
        index.add(embeddings)
        return index

    raise FileNotFoundError(
        "Neither faiss_index.bin nor embeddings.npy found. "
        "Run python src/semantic.py to build the index."
    )


def load_model() -> SentenceTransformer:
    return SentenceTransformer(MODEL_NAME)


def embedding_search(
    query: str,
    index: faiss.Index,
    docs: List[Document],
    model: SentenceTransformer,
    top_k: int = 5,
) -> List[dict]:
    """
    Retrieve the top-k documents for a query using dense semantic search.

    The query is embedded with the same model used to build the index, then
    compared against document vectors via cosine similarity (inner product
    after L2 normalization).
    """
    query_embedding = model.encode([query]).astype('float32')
    faiss.normalize_L2(query_embedding)
    scores, indices = index.search(query_embedding, top_k)
    return [
        {
            'title': docs[i].product_title,
            'text': docs[i].review_text,
            'rating': docs[i].rating,
            'score': float(scores[0][rank]),
        }
        for rank, i in enumerate(indices[0])
    ]

if __name__ == '__main__':
    from utils import load_corpus, build_documents

    CORPUS_PATH = Path(__file__).resolve().parent.parent / 'data/processed/corpus.parquet'

    df = load_corpus(CORPUS_PATH)
    docs = build_documents(df)

    print('Building FAISS index...')
    model = load_model()
    faiss_index, _ = build_semantic_index(docs, model)
    save_semantic_index(faiss_index)
    print('FAISS index saved.')