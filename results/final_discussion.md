# Final Discussion

## Step 1: Improved Workflow

### Dataset Scaling

- **Number of products used**: 135,701 documents (reviews joined with product metadata) from the Musical Instruments category of the Amazon Reviews 2023 dataset
- **Changes to sampling strategy**: In Milestones 1 we worked with a 500-document sample but for the final submission we had 135701 documents sampling 5% of the corpus for faster processing.

### LLM Experiment

**Models compared**:

| Model | Family | Size | Provider |
|---|---|---|---|
| `llama-3.1-8b-instant` | Llama 3.1 | 8B | Groq API |
| `llama-3.3-70b-versatile` | Llama 3.3 | 70B | Groq API |

**Prompt used** (identical for both models across all queries):

You are a helpful Amazon shopping assistant specialising in musical instruments.
You will be given real product reviews and metadata. Use them to answer the question.
Summarise what the reviews say — do not make up information not present in the context.
If the reviews are relevant, always give an answer. Only say you don't know if the context
is completely unrelated to the question. Cite product titles when relevant.


**Results**:

| Query | llama-3.1-8b | llama-3.3-70b |
|---|---|---|
| Best acoustic guitar for beginners under $100 | Listed two options with prices and ratings, somewhat concise and accurate | Focused on one product with direct review quotes and was more grounded |
| Durable microphone stand for live performances | Recommended Tripod Boom stand, noted plastic hinges concern | Same recommendation but also surfaced a second option with context |
| Good drum kit for small apartments | Listed multiple options with reasoning per product | More selective as it focused on 3 best fits with clearer justification |
| Recommended violin strings for intermediate players | Recommended 2 strings with brief rationale | Recommended 3 strings, cited specific reviewer quotes more precisely |
| Best keyboard for learning piano at home | Acknowledged limited context and gave a recommendation | Same recommendation also noted the retrieval limitation |

**Key observations**:

- Both models produced relevant, grounded answers and did not introduce clearly fabricated products, though the 8B model occasionally relied on weaker or indirect reasoning.
- The 70B model consistently provided more precise evidence usage, often citing or closely paraphrasing reviewer language rather than generalizing.
- The 8B model tended to list more options without strong prioritization, while the 70B model was more selective and better aligned with the specific constraints of each query.
- The 70B model showed noticeably better handling overall.

**Model choice**: We updated the pipeline default to `llama-3.3-70b-versatile` as it produced more precise and better-cited answers.

## Step 2: Additional Feature (scale to > 100k)

To ensure the pipeline could scale beyond the initial 500 document corpus sample, and even further than the 5% currently in use, we made several optimisations across data, indexing, and retrieval.

**Corpus storage**: The original `build_documents()` function (from `utils.py`) used pandas iterrows() to convert the corpus DataFrame into Document objects, which is significantly slower than vectorised alternatives for large datasets. This was replaced with `df.to_dict("records")`, reducing object construction time substantially.

**BM25 index construction**: Previously, all 135,000 documents were tokenized from scratch on every index rebuild. A tokens column was added to `corpus.parquet` at build time, so that subsequent index builds read pre-computed tokens directly from disk rather than re-running the full tokenization pipeline. Additionally, a redundant `tokenized_corpus.pkl` artifact (51 MB) from Milestone 1 was eliminated.

**Semantic index construction**: During document encoding, an unnecessary `np.ascontiguousarray()` call was removed. `SentenceTransformer.encode()` already returns a C-contiguous array, so this was allocating a full redundant copy of the embeddings matrix (~207 MB at 135k documents). The encoding batch size was also increased from 32 to 128, improving CPU throughput during the embedding step.

**Hybrid retrieval**: The most significant query-time inefficiency was in the RRF fusion step: both the BM25 and FAISS retrievers were fetching the full corpus (135,000 results) on every query before fusing rankings. Since RRF only requires a candidate pool reasonably larger than the final top-k, this was capped at `max(top_k × 10, 200)` results per retriever. In theory, this should be enough for high-quality fusion while avoiding full-corpus sorting and vector search on every request.
  
## Step 3: Improve Documentation and Code Quality

### Documentation Update

Our `README.md` was already previously in line with the expectations of this final submission as we had the following listed:

- **Setup instructions**: Step-by-step environment setup using `conda`, including how to create a `.env` file with the required `GROQ_API_KEY`
- **Data pipeline**: Instructions for downloading the Musical Instruments dataset and running the corpus build step in `notebooks/milestone1_exploration.ipynb`
- **Index building**: Commands to rebuild both the FAISS semantic index and BM25 index after corpus changes:
  ```bash
  python src/semantic.py  
  python src/bm25.py       
  ```
- **Running the app**: Clear instructions for launching the Shiny app locally

### Code Quality Status 

- **No hardcoded paths**: All file paths use `pathlib.Path` relative to `__file__` or a `ROOT` variable, we have no absolute paths anywhere in `src/`
- **No hardcoded API keys**: Groq API key is loaded exclusively from `.env` via `python-dotenv`; `.env` is listed in `.gitignore`
- **Docstrings**: All functions across `utils.py`, `bm25.py`, `semantic.py`, `hybrid.py`, `rag_pipeline.py`, and `llm.py` include at least a one-line docstring describing purpose, inputs, and return value
- **Stale artifact removed**: The redundant `tokenized_corpus.pkl` artifact from Milestone 1 was eliminated with the BM25 index now only saving the `BM25Okapi` object, reducing disk usage
- **Embeddings fallback**: `semantic.py` now saves `embeddings.npy` immediately after encoding, before calling `faiss.write_index()`. This guards against the M1 macOS segfault.
- **Debug prints removed**: Removed `print("KEY: ...")` and `print(".env found at: ...")` statements from `llm.py` that were leaking API key metadata

## Step 4: Cloud Deployment Plan

### Data Storage

All data assets would be stored in Amazon S3, organised into separate buckets or prefixes by type. The raw Amazon Reviews `.jsonl.gz` files would live in a `data/raw/` prefix, serving as the single source of truth that is never modified. Processed and chunked documents (i.e., the cleaned text used to build the indexes) would be stored in `data/processed/`. The FAISS vector index would be serialised and stored as a binary file in `indexes/semantic/`, while the BM25 index would sit in `indexes/bm25/`. Using S3 means our compute instances can load these artifacts at startup without bundling large files into the deployment image.

### Compute

The Shiny app would be deployed on an AWS EC2 instance (e.g., a `t3.medium` for low traffic or a `c5.large` if necessary). We would containerise the app using Docker to ensure reproducibility, and use an Application Load Balancer in front of multiple EC2 instances (or an Auto Scaling Group) to handle concurrent users. Each instance would load the FAISS and BM25 indexes into memory from S3 at startup. For LLM inference, we would use the Anthropic or OpenAI API rather than Groq, as self-hosting a capable LLM on EC2 would require expensive GPU instances and OpenAI/Anthropic APIs would likely offer improved performance over Groq APIs.

### Streaming/Updates

To incorporate new products, we would set up a scheduled batch pipeline using AWS Lambda which would periodically fetch new product data, preprocesses it, and rebuild (or update) both the FAISS vector index and the BM25 index. The updated index files would then be pushed back to S3. Running EC2 instances would need to reload the indices, which could be triggered by a rolling restart or an SNS notification.
