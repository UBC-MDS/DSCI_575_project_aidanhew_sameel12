"""
RAG pipeline that retrieves context, builds a prompt, and generates an answer using the LLM.

Two pipelines are provided for us to use:
  - SemanticRAGPipeline : uses FAISS semantic retriever
  - HybridRAGPipeline : uses HybridRetriever (BM25 + semantic via RRF)

We can use the following code to test the pipelines:
    from rag_pipeline import HybridRAGPipeline
    from llm import load_llm

    llm = load_llm()
    pipeline = HybridRAGPipeline(llm, hybrid_retriever, top_k=5)
    answer, sources = pipeline.generate("Best acoustic guitar for beginners?")
"""

from typing import List, Tuple
import faiss
from sentence_transformers import SentenceTransformer

from utils import Document
from llm import load_llm
from semantic import embedding_search
from hybrid import HybridRetriever

from langchain_core.messages import HumanMessage

# ---------------------------------------------------------------------------
# Prompt design and context building
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """You are a helpful Amazon shopping assistant specialising in musical instruments.
You will be given real product reviews and metadata. Use them to answer the question.
Summarise what the reviews say and do not make up information not present in the context.
If the reviews are relevant, always give an answer. Only say you don't know if the context is completely unrelated to the question.
Cite product titles when relevant."""


def build_context(docs: List[Document]) -> str:
    """This formats a list of retrieved Documents into a readable context block."""
    blocks = []
    for i, d in enumerate(docs, start=1):
        blocks.append(
            f"[{i}] Title: {d.product_title}\n"
            f" Rating: {d.rating}/5 (avg: {d.average_rating}/5)\n"
            f" Price: {d.price}\n"
            f" Review: {d.review_text[:300]}"
        )
    return "\n\n".join(blocks)


def build_prompt(query: str, context: str) -> str:
    """This combinesn the system prompt, retrieved context, and user query into a single prompt string."""
    return (
        f"{SYSTEM_PROMPT}\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}\n\n"
        f"Answer:"
    )


# ---------------------------------------------------------------------------
# Semantic RAG Pipeline
# ---------------------------------------------------------------------------

class SemanticRAGPipeline:
    """RAG pipeline that uses FAISS semantic retrieval."""

    def __init__(
        self,
        llm,
        faiss_index: faiss.Index,
        docs: List[Document],
        model: SentenceTransformer,
        top_k: int = 5,
    ):
        self.llm = llm
        self.faiss_index = faiss_index
        self.docs = docs
        self.model = model
        self.top_k = top_k

    def retrieve(self, query: str) -> List[Document]:
        results = embedding_search(query, self.faiss_index, self.docs, self.model, top_k=self.top_k)
        # Map dict results back to Document objects
        title_to_doc = {}
        seen = set()
        retrieved = []
        for r in results:
            # find first matching doc not yet seen do this to handle duplicate titles safely
            for doc in self.docs:
                if doc.product_title == r["title"] and id(doc) not in seen:
                    seen.add(id(doc))
                    retrieved.append(doc)
                    break
        return retrieved

    def generate(self, query: str) -> Tuple[str, List[Document]]:
        """
        This runs the full RAG pipeline and returns (answer_string, list_of_source_Documents).
        """
        retrieved = self.retrieve(query)
        context = build_context(retrieved)
        prompt = build_prompt(query, context)
        response = self.llm.invoke([HumanMessage(content=prompt)])
        return response.content, retrieved


# ---------------------------------------------------------------------------
# Hybrid RAG Pipeline
# ---------------------------------------------------------------------------

class HybridRAGPipeline(SemanticRAGPipeline):
    """
    This RAG pipeline uses hybrid retrieval thus combining BM25 and semantic search via RRF.
    We'll inherit context building, prompt, and generation from SemanticRAGPipeline, with only the retrieve method being overridden.
    """

    def __init__(self, llm, hybrid_retriever: HybridRetriever, top_k: int = 5):
        self.llm = llm
        self.hybrid_retriever = hybrid_retriever
        self.top_k = top_k

    def retrieve(self, query: str) -> List[Document]:
        return self.hybrid_retriever.retrieve(query, top_k=self.top_k)