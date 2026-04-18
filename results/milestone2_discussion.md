# Milestone 2 Discussion

## 1. LLM Choice

**Model:** `llama-3.1-8b-instant` via Groq API  
**Library:** `langchain-groq`

**Rationale:**

- We thought running locally on an M1 Air without a discrete GPU makes loading a 7B+ model via HuggingFace impractical for interactive use.
- Groq's inference API provides hosted Llama 3 8B with very low latency and is thus well-suited for iterative RAG development.
- The free tier should be sufficient for the evaluation queries in this milestone.
- `ChatGroq` integrates cleanly with LangChain's `ChatPromptTemplate` and `StrOutputParser`, which we will use in the RAG pipeline.
- `temperature=0.2` was chosen to keep answers factual and reduce hallucination which is what we'd want for querying and looking through Amazon reviews.
   
---

## 2. Evaluation Queries

We reused the five selected queries from Milestone 1 to allow for a direct comparison between retrieval-only and RAG outputs.

| # | Query | Type |
|---|---|---|
| 1 | acoustic guitar strings | Keyword |
| 2 | instrument for someone who just started music lessons | Semantic |
| 3 | something to keep my guitar in tune | Semantic |
| 4 | practice without disturbing neighbours | Semantic |
| 5 | best beginner electric guitar for rock under 300 dollars | Complex |

---

## 3. Qualitative Evaluation Results

We ran the Hybrid RAG pipeline on each query and rated each generated answer on three yes/no dimensions.

| Query | Accuracy | Completeness | Fluency |
|---|---|---|---|
| acoustic guitar strings | Yes | Yes | Yes |
| instrument for someone who just started music lessons | Yes | Yes | Yes |
| something to keep my guitar in tune | Yes | Yes | Yes |
| practice without disturbing neighbours | No | No | Yes |
| best beginner electric guitar for rock under 300 dollars | Yes | No | Yes |

---

## 4. Per-Query Notes

### Query 1 — "acoustic guitar strings" [KEYWORD]
**Answer:** The model recommended four specific acoustic string sets (D'Addario Phosphor Bronze, Ernie Ball Earthwood, and two Elixir options) with prices and ratings.  
**Accuracy (Yes):** All recommended products are genuine acoustic guitar string sets that are highly rated and correctly described.  
**Completeness (Yes):** The answer directly addresses the query, providing multiple options at different price points.  
**Fluency (Yes):** The response is clearly structured and easy to read.

---

### Query 2 — "instrument for someone who just started music lessons" [SEMANTIC]
**Answer:** The model recommended three beginner instruments: a Pyle Classical Acoustic Guitar Kit, a Ranch Tenor Ukulele, and a Lohanu Concert Ukulele Bundle, noting that the latter two come with accessories and learning resources.  
**Accuracy (Yes):** All three are legitimate beginner instruments with strong review support, and the details cited (free online lessons, bundle accessories) are grounded in the retrieved reviews.  
**Completeness (Yes):** The answer covers multiple instrument types and explains why each is suitable for a beginner, addressing the intent of the query well.  
**Fluency (Yes):** The response is well-organised and reads naturally.

---

### Query 3 — "something to keep my guitar in tune" [SEMANTIC]
**Answer:** The model recommended three clip-on tuners (Snark SN1, D'Addario Micro Headstock Tuner, Snark SN-8) all priced under $20.  
**Accuracy (Yes)** All three products are guitar tuners, which is exactly what the query is asking for. This is a significant improvement over the previous evaluation where the model incorrectly recommended guitar strings for this query.  
**Completeness (Yes)** The answer provides multiple relevant options with a useful price note.  
**Fluency (Yes):** The response is concise and easy to follow.

---

### Query 4 — "practice without disturbing neighbours" [SEMANTIC]
**Answer:** The model recommended the Evans RealFeel 12" Drum Practice Pad, noting that a review described it as feeling good and being suitable for simulating other sounds.  
**Accuracy (No):** While a drum practice pad is a reasonable quiet-practice product, the justification is very weak: "feels good" and "simulate other sounds" is a poor rationale, and the other four retrieved sources (wind chimes, a singing bowl, a piano note chart, a violin mute) were largely irrelevant. The recommendation feels incidental rather than grounded.  
**Completeness (No):** The answer addresses only one instrument type (drums) and ignores the broader question of how to practice quietly across instruments.  
**Fluency (Yes):** The response is grammatically clear and readable.

---

### Query 5 — "best beginner electric guitar for rock under 300 dollars" [COMPLEX]
**Answer:** The model recommended the Best Choice Products 39in Beginner Electric Guitar Starter Kit at $139.99, citing its 4.0/5 rating.  
**Accuracy (Yes):** The recommended product is a genuine beginner electric guitar kit priced under $300, so the answer is factually grounded in the retrieved context.  
**Completeness (No):** The answer names only one option and does not address the "for rock" constraint at all. A more complete answer would discuss playability, pickup type, or amplifier suitability for rock music, none of which the model mentions.  
**Fluency (Yes):** The response is short but clearly written.

---

## 5. Discussion

### Key Observations

With a larger corpus, the Hybrid RAG pipeline produced a substantive answer for all 5 queries, compared to only 2 out of 5 in our previous evaluation on the smaller 473-document index. This confirms that retrieval coverage was the dominant bottleneck before — the LLM generates useful answers when the retriever surfaces relevant documents, and fails when it does not. Accuracy was high for the three keyword and straightforward semantic queries, but the pipeline still struggled with the two harder queries (quiet practice and the complex guitar query), where either the retrieved context was only loosely relevant or the query had constraints (instrument type, genre) that the retriever could not fully satisfy.

### 2 Limitations of the Hybrid RAG Workflow

1. **The retriever cannot enforce multi-constraint queries.** For "best beginner electric guitar for rock under 300 dollars", the pipeline returned a valid electric guitar but completely ignored the "for rock" constraint. Neither BM25 nor semantic search has a mechanism to jointly satisfy genre suitability, skill level, and price simultaneously — the LLM then generates from whatever is retrieved without flagging that a constraint was missed.

2. **The LLM generates from weak context rather than declining.** For Query 4, the retrieved documents included wind chimes and a singing bowl, which have nothing to do with quiet practice. Rather than saying it lacked sufficient grounding, the model picked the least irrelevant result (the drum pad) and produced a weakly justified recommendation. This over-generation on loosely related context can be more misleading than a refusal would be.

### Suggestions for Improving Performance

- **Add a re-ranker before generation.** Applying a cross-encoder re-ranker after the hybrid retriever would filter out weakly relevant documents (like wind chimes for a quiet practice query) before they reach the LLM, reducing the chance of poorly grounded answers.
- **Improve the prompt to enforce constraint checking.** Adding an explicit instruction such as "Only recommend products that satisfy all constraints stated in the query. If a constraint cannot be verified from the context, say so" would push the model to acknowledge when conditions like "for rock" or "under $300" are unverifiable from the retrieved reviews.
- **Expand metadata filtering.** Adding a pre-retrieval filter on product category (e.g. restricting to electric guitars for Query 5) before running BM25 and semantic search would reduce noise in the retrieved context and improve precision for constrained queries.