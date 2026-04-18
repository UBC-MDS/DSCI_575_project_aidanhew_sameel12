# Milestone 2 Discussion

## 1. LLM Choice

**Model:** `llama-3.1-8b-instant` via Groq API  
**Library:** `langchain-groq`

**Rationale:**
- We though running locally on an M1 Air without a discrete GPU makes loading a 7B+ model via HuggingFace 
  impractical for interactive use.
- Groq's inference API provides hosted Llama 3 8B with very low latency and is thus
  well-suited for iterative RAG development.
- The free tier should be sufficient for the evaluation queries in this milestone.
- `ChatGroq` integrates cleanly with LangChain's `ChatPromptTemplate` and `StrOutputParser`, 
  which we will use in the RAG pipeline.
- `temperature=0.2` was chosen to keep answers factual and reduce hallucination 
   which is what we'd want for querying and looking through Amazon reviews.
   