import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

from shiny import App, ui, reactive, render

from utils import load_corpus, build_documents
from bm25 import load_bm25_index, bm25_search
from semantic import load_model, load_semantic_index, embedding_search
from hybrid import HybridRetriever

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


hybrid_retriever = HybridRetriever(bm25, faiss_index, docs, model)

def stars(rating: float) -> str:
    full = int(round(rating))
    return '★' * full + '☆' * (5 - full)


def result_card(result: dict) -> ui.Tag:
    return ui.div(
        ui.h4(result['title']),
        ui.p(stars(result['rating']) + f"  ({result['rating']})"),
        ui.p(result['text'][:200] + '...'),
        ui.p(ui.tags.small(f"Score: {result['score']:.4f}")),
        style = 'border: 1px solid #ddd; border-radius: 6px; padding: 12px; margin-bottom: 10px;'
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
                choices = ['BM25', 'Semantic', 'Hybrid'],
                selected = 'BM25',
            ),
            ui.input_text('query', 'Search query', placeholder = 'e.g. acoustic guitar for beginners'),
            ui.input_action_button('search', 'Search', class_ = 'btn-primary'),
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
        if mode == 'BM25':
            hits = bm25_search(query, bm25, docs, top_k = TOP_K)
        elif mode == 'Semantic':
            hits = embedding_search(query, faiss_index, docs, model, top_k = TOP_K)
        else:
            hits = hybrid_retriever.search(query, top_k=TOP_K)

        if not hits:
            return ui.p('No results found.')

        return ui.div(*[result_card(r) for r in hits])


app = App(app_ui, server)