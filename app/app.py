import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

from shiny import App, ui, reactive, render

from utils import load_corpus, build_documents
from bm25 import load_bm25_index, bm25_search
from semantic import load_model, load_semantic_index, embedding_search
from hybrid import HybridRetriever
from rag_pipeline import HybridRAGPipeline
from llm import load_llm

_ROOT = Path(__file__).resolve().parent.parent
CORPUS_PATH = _ROOT / 'data/processed/corpus.parquet'
TOP_K = 5
RRF_K = 60


# ---------------------------------------------------------------------------
# Load indexes once at startup
# ---------------------------------------------------------------------------
df = load_corpus(CORPUS_PATH)
docs = build_documents(df)
bm25, tokenized_corpus = load_bm25_index()
faiss_index = load_semantic_index()
model = load_model()
llm = load_llm()

hybrid_retriever = HybridRetriever(bm25, faiss_index, docs, model)
hybrid_rag_pipeline = HybridRAGPipeline(llm, hybrid_retriever, top_k=TOP_K)

def stars(rating: float) -> str:
    full = int(round(rating))
    return '★' * full + '☆' * (5 - full)


def result_card(result: dict) -> ui.Tag:
    return ui.div(
        ui.h4(result['title']),
        ui.p(stars(result['rating']) + f"  ({result['rating']})"),
        ui.p(result['text'][:200] + '...'),
        ui.p(ui.tags.small(f"Score: {result['score']:.4f}")),
        style='border: 1px solid #ddd; border-radius: 6px; padding: 12px; margin-bottom: 10px;'
    )


def rag_source_card(doc, idx: int) -> ui.Tag:
    return ui.div(
        ui.p(ui.tags.strong(f"[{idx}] {doc.product_title}"),),
        ui.p(stars(doc.rating) + f"  ({doc.rating})"),
        ui.p(doc.review_text[:200] + '...'),
        style='border: 1px solid #ddd; border-radius: 6px; padding: 12px; margin-bottom: 10px;'
    )


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
app_ui = ui.page_fluid(
    ui.h2('Amazon Product Search'),
    ui.layout_sidebar(
        ui.sidebar(
            ui.input_radio_buttons(
                'mode',
                'Search mode',
                choices=['Search Only', 'RAG Mode'],
                selected='Search Only',
            ),
            ui.panel_conditional(
                "input.mode === 'Search Only'",
                ui.input_radio_buttons(
                    'search_method',
                    'Retrieval method',
                    choices=['BM25', 'Semantic', 'Hybrid'],
                    selected='BM25',
                ),
            ),
            ui.input_text('query', 'Search query', placeholder='e.g. acoustic guitar for beginners'),
            ui.input_action_button('search', 'Search', class_='btn-primary'),
        ),
        ui.output_ui('results'),
    ),
)


# ---------------------------------------------------------------------------
# Server
# ---------------------------------------------------------------------------
def server(input, output, session):
    @output
    @render.ui
    @reactive.event(input.search)
    def results():
        query = input.query().strip()
        if not query:
            return ui.p('Enter a query and press Search.')

        mode = input.mode()

        if mode == 'Search Only':
            method = input.search_method()
            if method == 'BM25':
                hits = bm25_search(query, bm25, docs, top_k=TOP_K)
            elif method == 'Semantic':
                hits = embedding_search(query, faiss_index, docs, model, top_k=TOP_K)
            else:
                hits = hybrid_retriever.search(query, top_k=TOP_K)

            if not hits:
                return ui.p('No results found.')
            return ui.div(*[result_card(r) for r in hits])

        else:
            answer, sources = hybrid_rag_pipeline.generate(query)

            answer_panel = ui.div(
                ui.h3('RAG Answer'),
                ui.p(answer[:1000] + ('...' if len(answer) > 1000 else '')),
                style='background-color: #f0f4ff; border-radius: 6px; padding: 16px; margin-bottom: 20px;'
            )

            if not sources:
                return ui.div(answer_panel, ui.p('No sources retrieved.'))

            sources_panel = ui.div(
                ui.h4('Retrieved Sources'),
                *[rag_source_card(doc, i + 1) for i, doc in enumerate(sources)]
            )

            return ui.div(answer_panel, sources_panel)


app = App(app_ui, server)