# Final Discussion

## Step 1: Improve Your Workflow

### Dataset Scaling
- Number of products used
- Changes to sampling strategy (if any)

### LLM Experiment
- Models compared (name, family, size)
- Results and discussions
    - Prompt used (copy it here)
    - Results
- Which model you chose and why

## Step 2: Additional Feature (state which option you chose)

To ensure the pipeline could scale beyond the initial 500 document corpus sample, and even further than the 5% currently in use, we made several optimisations across data, indexing, and retrieval.

**Corpus storage**: The original `build_documents()` function (from `utils.py`) used pandas iterrows() to convert the corpus DataFrame into Document objects, which is significantly slower than vectorised alternatives for large datasets. This was replaced with `df.to_dict("records")`, reducing object construction time substantially.

**BM25 index construction**: Previously, all 135,000 documents were tokenized from scratch on every index rebuild. A tokens column was added to `corpus.parquet` at build time, so that subsequent index builds read pre-computed tokens directly from disk rather than re-running the full tokenization pipeline. Additionally, a redundant `tokenized_corpus.pkl` artifact (51 MB) from Milestone 1 was eliminated.

**Semantic index construction**: During document encoding, an unnecessary `np.ascontiguousarray()` call was removed. `SentenceTransformer.encode()` already returns a C-contiguous array, so this was allocating a full redundant copy of the embeddings matrix (~207 MB at 135k documents). The encoding batch size was also increased from 32 to 128, improving CPU throughput during the embedding step.

**Hybrid retrieval**: The most significant query-time inefficiency was in the RRF fusion step: both the BM25 and FAISS retrievers were fetching the full corpus (135,000 results) on every query before fusing rankings. Since RRF only requires a candidate pool reasonably larger than the final top-k, this was capped at `max(top_k × 10, 200)` results per retriever. In theory, this should be enough for high-quality fusion while avoiding full-corpus sorting and vector search on every request.
  
## Step 3: Improve Documentation and Code Quality

### Documentation Update
- Summary of `README` improvements

### Code Quality Changes
- Summary of cleanups

## Step 4: Cloud Deployment Plan

### Data Storage

All data assets would be stored in Amazon S3, organised into separate buckets or prefixes by type. The raw Amazon Reviews `.jsonl.gz` files would live in a `data/raw/` prefix, serving as the single source of truth that is never modified. Processed and chunked documents (i.e., the cleaned text used to build the indexes) would be stored in `data/processed/`. The FAISS vector index would be serialised and stored as a binary file in `indexes/semantic/`, while the BM25 index would sit in `indexes/bm25/`. Using S3 means our compute instances can load these artifacts at startup without bundling large files into the deployment image.

### Compute

The Shiny app would be deployed on an AWS EC2 instance (e.g., a `t3.medium` for low traffic or a `c5.large` if necessary). We would containerise the app using Docker to ensure reproducibility, and use an Application Load Balancer in front of multiple EC2 instances (or an Auto Scaling Group) to handle concurrent users. Each instance would load the FAISS and BM25 indexes into memory from S3 at startup. For LLM inference, we would use the Anthropic or OpenAI API rather than Groq, as self-hosting a capable LLM on EC2 would require expensive GPU instances and OpenAI/Anthropic APIs would likely offer improved performance over Groq APIs.

### Streaming/Updates

To incorporate new products, we would set up a scheduled batch pipeline using AWS Lambda which would periodically fetch new product data, preprocesses it, and rebuild (or update) both the FAISS vector index and the BM25 index. The updated index files would then be pushed back to S3. Running EC2 instances would need to reload the indices, which could be triggered by a rolling restart or an SNS notification.
