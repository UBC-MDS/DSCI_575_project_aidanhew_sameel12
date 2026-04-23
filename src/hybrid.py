"""
Hybrid retriever that combines BM25 and semantic search via Reciprocal Rank Fusion (RRF).

Provides us with the following class:
  - HybridRetriever class:
      .retrieve(query, top_k) -> list[Document]  (for RAG pipeline)
      .search(query, top_k) -> list[dict]  (for app/UI, same shape as bm25_search)
"""

from typing import List
from rank_bm25 import BM25Okapi
import faiss
from sentence_transformers import SentenceTransformer

from utils import Document, tokenize
from bm25 import bm25_search
from semantic import embedding_search

RRF_K = 60  # seems to be the standard default used around, using this prevents the highest-ranked documents from dominating too heavily. 


class HybridRetriever:
    def __init__(
        self,
        bm25: BM25Okapi,
        faiss_index: faiss.Index,
        docs: List[Document],
        model: SentenceTransformer,
        rrf_k: int = RRF_K,
    ):
        self.bm25 = bm25
        self.faiss_index = faiss_index
        self.docs = docs
        self.model = model
        self.rrf_k = rrf_k

    def _rrf_fuse(
        self,
        bm25_results: List[dict],
        sem_results: List[dict],
        top_k: int,
    ) -> List[dict]:
        """
        Reciprocal Rank Fusion over two ranked result lists from bm25 and semantic search.
        Returns top_k results as list[dict] with an updated 'score' key.
        """
        rrf_scores: dict[str, float] = {}
        for rank, result in enumerate(bm25_results):
            key = result["title"]
            rrf_scores[key] = rrf_scores.get(key, 0) + 1 / (self.rrf_k + rank + 1)
        for rank, result in enumerate(sem_results):
            key = result["title"]
            rrf_scores[key] = rrf_scores.get(key, 0) + 1 / (self.rrf_k + rank + 1)

        top_titles = sorted(rrf_scores, key=lambda t: rrf_scores[t], reverse=True)[:top_k]
        title_to_doc = {r["title"]: r for r in bm25_results}
        return [
            {**title_to_doc[t], "score": round(rrf_scores[t], 4)}
            for t in top_titles
            if t in title_to_doc
        ]

    def search(self, query: str, top_k: int = 5) -> List[dict]:
        """
        Hybrid search returning list[dict] is the same shape as bm25_search and embedding_search.
        Used by the Shiny app for the Search mode UI.
        """
        rrf_pool = max(top_k * 10, 200)
        bm25_results = bm25_search(query, self.bm25, self.docs, top_k=rrf_pool)
        sem_results = embedding_search(query, self.faiss_index, self.docs, self.model, top_k=rrf_pool)
        return self._rrf_fuse(bm25_results, sem_results, top_k)

    def retrieve(self, query: str, top_k: int = 5) -> List[Document]:
        """
        Hybrid retrieval returning list[Document] which isused by the RAG pipeline.
        Maps fused dict results back to Document objects via doc_id lookup.
        """
        fused = self.search(query, top_k=top_k)
        seen = set()
        retrieved = []
        for r in fused:
            for doc in self.docs:
                if doc.product_title == r["title"] and id(doc) not in seen:
                    seen.add(id(doc))
                    retrieved.append(doc)
                    break
        return retrieved