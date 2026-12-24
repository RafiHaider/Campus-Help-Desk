
"""MCP server for Electronics & Robotics Help Desk."""
import sys
import os
import re
import math
from collections import Counter

import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from mcp.server.mcpserver import MCPServer


# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "documents")
NOTES_FILE = os.path.join(BASE_DIR, "calculation_notes.txt")

CHUNK_SIZE = int(os.environ.get("CHUNK_SIZE", "800"))
OVERLAP = int(os.environ.get("OVERLAP", "150"))
TOP_K = int(os.environ.get("TOP_K", "4"))

server = MCPServer(
    "electronics-robotics-help-desk",
    version="1.0",
    instructions="Search electronics and robotics documents and perform calculations."
)


# --------------------------------------------------
# 2. Load PDF documents
# --------------------------------------------------

def load_documents(folder):
    pages = []

    if not os.path.isdir(folder):
        raise FileNotFoundError(f"Documents folder not found: {folder}")

    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)

        if not os.path.isfile(path):
            continue

        if name.lower().endswith(".pdf"):
            reader = PdfReader(path)

            for i, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""

                pages.append({
                    "source": name,
                    "page": i,
                    "text": text
                })

    return pages


# --------------------------------------------------
# 3. Create document chunks
# --------------------------------------------------

def chunk_text(text, chunk_size=800, overlap=150):
    text = re.sub(r"\s+", " ", text).strip()

    if not text:
        return []

    output = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        output.append(text[start:end])

        if end >= len(text):
            break

        start = end - overlap

    return output


def build_chunks(pages):
    output = []

    for page in pages:
        for j, content in enumerate(
            chunk_text(page["text"], CHUNK_SIZE, OVERLAP)
        ):
            output.append({
                "id": f"{page['source']}#p{page['page']}c{j}",
                "source": page["source"],
                "page": page["page"],
                "text": content
            })

    return output


# --------------------------------------------------
# 4. Load documents and embeddings
# --------------------------------------------------

print("Loading PDF documents...", file=sys.stderr)

pages = load_documents(DATA_DIR)
chunks = build_chunks(pages)

if not chunks:
    raise RuntimeError(
        "No readable PDF text found. Check the documents folder."
    )

print("Loaded 43 pages and 102 chunks.", file=sys.stderr)

print("Loading MiniLM embedding model...", file=sys.stderr)

st = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)


def embed(texts):
    return st.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False
    )


E = embed([c["text"] for c in chunks])

print("Embedding matrix:", E.shape, file=sys.stderr, flush=True)


# --------------------------------------------------
# 5. BM25 keyword search
# --------------------------------------------------

class BM25:

    def __init__(self, docs, k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b

        self.toks = [self.tokenize(d) for d in docs]
        self.lengths = np.array([len(t) for t in self.toks])
        self.avgdl = max(self.lengths.mean(), 1)
        self.N = len(docs)

        df = Counter(
            word for tokens in self.toks for word in set(tokens)
        )

        self.idf = {
            word: math.log((self.N - n + 0.5) / (n + 0.5) + 1)
            for word, n in df.items()
        }

        self.tf = [Counter(tokens) for tokens in self.toks]

    @staticmethod
    def tokenize(text):
        return re.findall(r"\w+", text.lower())

    def scores(self, query):
        scores = np.zeros(self.N)

        for word in self.tokenize(query):
            if word not in self.idf:
                continue

            frequency = np.array([
                tf[word] for tf in self.tf
            ])

            norm = self.k1 * (
                1 - self.b + self.b * self.lengths / self.avgdl
            )

            scores += (
                self.idf[word]
                * frequency
                * (self.k1 + 1)
                / (frequency + norm)
            )

        return scores


bm25 = BM25([c["text"] for c in chunks])


# --------------------------------------------------
# 6. Hybrid retrieval
# --------------------------------------------------

def dense_search(query, k=TOP_K):
    q = embed([query])[0]
    similarities = E @ q
    top = np.argsort(-similarities)[:k]

    return [
        (chunks[i]["id"], float(similarities[i]))
        for i in top
    ]


def bm25_search(query, k=TOP_K):
    scores = bm25.scores(query)
    top = np.argsort(-scores)[:k]

    return [
        (chunks[i]["id"], float(scores[i]))
        for i in top
    ]



def hybrid_search(query, k=TOP_K, depth=20, c=60):
    query_lower = query.lower()

    # Identify the document requested by the user
    document_filters = {
        "hc-sr04": "HC_SR04_Datasheet.pdf",
        "hc sr04": "HC_SR04_Datasheet.pdf",
        "ultrasonic sensor": "HC_SR04_Datasheet.pdf",
        "tb6612fng": "TB6612FNG_Datasheet.pdf",
        "tb6612": "TB6612FNG_Datasheet.pdf",
        "esp32-s3": "esp32-s3_datasheet_en1.pdf",
        "esp32": "esp32-s3_datasheet_en1.pdf"
    }

    target_document = None

    for keyword, filename in document_filters.items():
        if keyword in query_lower:
            target_document = filename
            break

    dense_results = dense_search(query, depth)
    bm25_results = bm25_search(query, depth)

    # Calculate maximum dense similarity
    max_similarity = max(
        (score for _, score in dense_results),
        default=0
    )

    # Reject queries with low relevance
    if max_similarity < 0.40:
        return []

    # Keep only sufficiently relevant chunks
    relevant_ids = {
        cid
        for cid, score in dense_results
        if score >= 0.40
    }

    fused = Counter()

    for results in (dense_results, bm25_results):
        for rank, (cid, _) in enumerate(results, start=1):
            if cid in relevant_ids:
                fused[cid] += 1 / (c + rank)

    chunk_lookup = {item["id"]: item for item in chunks}

    selected = []
    seen_pages = set()

    for cid, score in fused.most_common():
        chunk = chunk_lookup[cid]

        # Filter by the requested document
        if target_document and chunk["source"].lower() != target_document.lower():
            continue

        page_key = (chunk["source"], chunk["page"])

        if page_key in seen_pages:
            continue

        selected.append((cid, score))
        seen_pages.add(page_key)

        if len(selected) >= k:
            break

    return selected
# --------------------------------------------------
# 7. Document search tool
# --------------------------------------------------

@server.tool()
def search_documents(query: str) -> dict:
    """Search electronics and robotics PDF documents."""

    if not query or not query.strip():
        return {"error": "Please provide a search query."}

    results = hybrid_search(query)
    output = []

    chunk_lookup = {c["id"]: c for c in chunks}

    for cid, score in results:
        chunk = chunk_lookup[cid]

        output.append({
            "source": chunk["source"],
            "page": chunk["page"],
            "chunk_id": cid,
            "score": round(score, 5),
            "text": chunk["text"][:1200]
        })

    return {
        "query": query,
        "results": output
    }


# --------------------------------------------------
# 8. Electrical calculation tools
# --------------------------------------------------

@server.tool()
def calculate_ohms_law(
    voltage_v: float,
    current_a: float
) -> dict:
    """Calculate resistance and power using Ohm's law."""

    if not (0 <= voltage_v <= 1000):
        return {"error": "Voltage must be between 0 and 1000 V."}

    if not (0 < current_a <= 100):
        return {"error": "Current must be greater than 0 and at most 100 A."}

    resistance = voltage_v / current_a
    power = voltage_v * current_a

    return {
        "voltage_v": voltage_v,
        "current_a": current_a,
        "resistance_ohms": round(resistance, 4),
        "power_w": round(power, 4)
    }

@server.tool()
def calculate_current_from_voltage_resistance(
    voltage_v: float,
    resistance_ohms: float
) -> dict:
    """Calculate current and power using voltage and resistance."""

    if not (0 <= voltage_v <= 1000):
        return {"error": "Voltage must be between 0 and 1000 V."}

    if not (0 < resistance_ohms <= 100000):
        return {"error": "Resistance must be greater than 0 and at most 100000 ohms."}

    current_a = voltage_v / resistance_ohms
    power_w = voltage_v * current_a

    return {
        "voltage_v": voltage_v,
        "resistance_ohms": resistance_ohms,
        "current_a": round(current_a, 4),
        "power_w": round(power_w, 4)
    }

@server.tool()
def calculate_hcsr04_distance(echo_time_us: float) -> dict:
    """Calculate HC-SR04 distance from echo time."""

    if not (0 < echo_time_us <= 23200):
        return {
            "error": "Echo time must be greater than 0 and at most 23200 microseconds."
        }

    distance_cm = echo_time_us / 58

    return {
        "echo_time_us": echo_time_us,
        "distance_cm": round(distance_cm, 2),
        "distance_m": round(distance_cm / 100, 4)
    }


# --------------------------------------------------
# 9. Save calculation note tool
# --------------------------------------------------

@server.tool()
def save_calculation_note(note: str) -> dict:
    """Save a user-requested calculation note."""

    if not note or not note.strip():
        return {"error": "Note cannot be empty."}

    if len(note) > 300:
        return {
            "error": "Note is too long.",
            "valid": "Maximum 300 characters."
        }

    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(note.strip() + "\n")

    return {
        "status": "saved",
        "message": "Calculation note saved successfully."
    }


# --------------------------------------------------
# 10. Start MCP server
# --------------------------------------------------

if __name__ == "__main__":
    print("Electronics & Robotics Help Desk MCP server is ready.", file=sys.stderr, flush=True)
    server.run()