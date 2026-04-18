# DSCI 575 Final Project: Information Retrieval with BM25 and Embeddings

---

## Project Overview

This project builds an information retrieval and question-answering system over the [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/) dataset. We implement and compare two retrieval approaches, BM25 (keyword-based) and semantic search (embedding-based), combine them into a hybrid retriever, and extend the system with a Retrieval-Augmented Generation (RAG) pipeline using an LLM. An interactive web app allows users to query the system in both search and RAG modes.

---

## Dataset

We use the **Musical Instruments** category from the [Amazon Reviews 2023](https://amazon-reviews-2023.github.io/) dataset. The full dataset spans 571.54M reviews across 33 product categories. For this milestone we work with a sample of **135,701 reviews** from the Musical Instruments category.

Each record is drawn from two source files:
- `Musical_Instruments.jsonl.gz` — user reviews, ratings, and timestamps
- `meta_Musical_Instruments.jsonl.gz` — product titles, descriptions, and pricing

---

## Data Processing

### Fields Used
Each document passed to the retrieval systems is built from three fields concatenated into a single `document` string:

- `product_title` — the product name
- `review_title` — the user-written review headline
- `review_text` — the full review body

Additional metadata fields (`rating`, `average_rating`, `price`) are retained for display in the app but are not used for retrieval.

### Preprocessing
Text preprocessing is handled by `src/utils.py` and applied consistently to both the corpus and queries:

1. **Lowercasing** — all text is converted to lowercase
2. **Punctuation removal** — non-word, non-whitespace characters are stripped
3. **Whitespace normalization** — consecutive spaces are collapsed
4. **Stopword removal** — a minimal custom English stopword list is applied (e.g., 'the', 'and', 'is'). The list is intentionally small to avoid hurting recall on specific queries.

The processed corpus is saved to `data/processed/corpus.parquet`.

---

## Retrieval Workflows

### BM25 (`src/bm25.py`)
We use the `rank_bm25` package (`BM25Okapi`). The corpus is tokenized using the preprocessing pipeline in `utils.py`, and the resulting index is persisted to disk with `pickle` to avoid rebuilding on every app launch.

**To build and save the index:**
```bash
python src/bm25.py
```

This saves two files:

- `data/processed/bm25_index.pkl` — the BM25Okapi index
- `data/processed/tokenized_corpus.pkl` — the tokenized corpus

At query time, the query string is passed through the same tokenization pipeline before scoring.

---

### Semantic Search (`src/semantic.py`)
We use the `sentence-transformers` library with the `all-MiniLM-L6-v2` model to encode documents into dense vectors. The index is built using FAISS (`IndexFlatIP`) with L2-normalized embeddings, enabling cosine similarity search via inner product.

**To build and save the index:**
```bash
python src/semantic.py
```

This saves:

- `data/processed/faiss_index.bin` — the FAISS index

At query time, the query is embedded with the same model and L2-normalized before searching the index.

---

### Hybrid Search (`src/hybrid.py`)
The `HybridRetriever` class combines BM25 and semantic search using Reciprocal Rank Fusion (RRF). Each retriever produces a ranked list of documents independently, and the scores are merged into a single unified ranking. This improves robustness across both keyword and semantic queries.

---

### RAG Pipeline (`src/rag_pipeline.py`)
We implement two RAG pipelines on top of the retrieval systems:

- **SemanticRAGPipeline** — uses the FAISS semantic retriever
- **HybridRAGPipeline** — uses the hybrid BM25 + semantic retriever

Each pipeline follows three stages:

1. **Retriever** — fetches the top-k most relevant documents for the query
2. **Context builder** — formats retrieved documents into a structured prompt context
3. **LLM generator** — passes the query and context to the LLM to generate a grounded answer

We use `llama3-8b-8192` via the Groq API (`langchain_groq.ChatGroq`). A `GROQ_API_KEY` is required and should be set in your `.env` file.

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/UBC-MDS/DSCI_575_project_aidanhew_sameel12.git
cd DSCI_575_project_aidanhew_sameel12
```

### 2. Create and activate environment

```bash
conda env create -f environment.yml
conda activate 575_project
```

### 3. Load & Explore Data
Open and run `notebooks/milestone1_exploration.ipynb` to load, inspect, and preprocess the data.

### 4. Build BM25 Index
```bash
python src/bm25.py
```
Tokenizes the corpus and saves the BM25 index to `data/processed/` using pickle.

### 5. Build Semantic Index
```bash
python src/semantic.py
```
Generates sentence embeddings using `all-MiniLM-L6-v2` and saves the FAISS index to `data/processed/`.

### 6. Set up environment variables
Create a `.env` file in the project root:
```bash
GROQ_API_KEY=your_groq_api_key_here
```
You can obtain a free API key at [console.groq.com](https://console.groq.com/docs/models).

### 7. Build the RAG pipeline exploration notebook
Open and run `notebooks/milestone2_rag.ipynb` to explore the RAG pipeline components before running the app.

### 8. Run the App
```bash
shiny run app/app.py
```
The app will open in your browser. Select a search mode (BM25 / Semantic / Hybrid), enter a query, and view the top results.