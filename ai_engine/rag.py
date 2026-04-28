import os
import json
from pathlib import Path
from typing import List, Tuple

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# ---------------------------------------------------------------------------
# Embedding Model
# ---------------------------------------------------------------------------
class MiniLMEmbedding:
    """Wraps a MiniLM model for converting text to dense vectors.

    Uses the `sentence-transformers/all-MiniLM-L6-v2` checkpoint which is a
    lightweight, high‑quality embedding model suitable for local RAG.
    """

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        # Normalise embeddings for cosine similarity later.
        self._norm = lambda x: x / np.linalg.norm(x, axis=1, keepdims=True)

    def embed(self, texts: List[str]) -> np.ndarray:
        """Return a (len(texts), dim) numpy array of embeddings.
        The embeddings are L2‑normalised to enable dot‑product as cosine similarity.
        """
        vectors = self.model.encode(texts, show_progress_bar=False, convert_to_numpy=True)
        return self._norm(vectors)

# ---------------------------------------------------------------------------
# Vector Store (FAISS)
# ---------------------------------------------------------------------------
class FaissStore:
    """Simple wrapper around a FAISS index with persistence support.

    The index stores embeddings of documents and provides nearest‑neighbour
    retrieval. Persistence is handled via ``index_file`` and a separate JSON file
    that maps vector IDs to the original document text.
    """

    def __init__(self, dim: int, index_path: Path, metadata_path: Path):
        self.dim = dim
        self.index_path = index_path
        self.metadata_path = metadata_path
        # Use IndexFlatIP for inner‑product (cosine) similarity after normalisation.
        self.index = faiss.IndexFlatIP(dim)
        self.id_to_doc: List[str] = []
        self._load()

    def _load(self):
        if self.index_path.exists():
            faiss.read_index(str(self.index_path), self.index)
        if self.metadata_path.exists():
            self.id_to_doc = json.loads(self.metadata_path.read_text())
        else:
            self.id_to_doc = []

    def _save(self):
        faiss.write_index(self.index, str(self.index_path))
        self.metadata_path.write_text(json.dumps(self.id_to_doc))

    def add_documents(self, docs: List[str], embeddings: np.ndarray):
        """Add a batch of documents and their corresponding embeddings.
        ``embeddings`` must be L2‑normalised and have shape ``(n, dim)``.
        """
        n = embeddings.shape[0]
        ids = np.arange(len(self.id_to_doc), len(self.id_to_doc) + n).astype(np.int64)
        self.index.add_with_ids(embeddings, ids)
        self.id_to_doc.extend(docs)
        self._save()

    def search(self, query_emb: np.ndarray, top_k: int = 5) -> List[Tuple[str, float]]:
        """Return ``top_k`` closest documents with similarity scores.
        ``query_emb`` must be a **single** normalised vector of shape ``(1, dim)``.
        """
        distances, indices = self.index.search(query_emb, top_k)
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx < 0 or idx >= len(self.id_to_doc):
                continue
            results.append((self.id_to_doc[idx], float(dist)))
        return results

# ---------------------------------------------------------------------------
# RAG Pipeline
# ---------------------------------------------------------------------------
class RAGPipeline:
    """Combines the embedding model, FAISS store, and a local LLM generator.

    The workflow is:
    1. Embed the user query.
    2. Retrieve the most relevant document chunks.
    3. Construct a prompt that includes these chunks.
    4. Feed the prompt to ``LocalLLM`` (defined in ``reasoning.py``).
    """

    def __init__(self, llm, embedding: MiniLMEmbedding, store: FaissStore):
        self.llm = llm
        self.embedding = embedding
        self.store = store

    def answer(self, query: str, top_k: int = 5, max_tokens: int = 512) -> str:
        # 1️⃣ Embed the query
        q_emb = self.embedding.embed([query])
        # 2️⃣ Retrieve relevant docs
        docs = self.store.search(q_emb, top_k=top_k)
        # 3️⃣ Build the RAG prompt
        context = "\n\n---\n\n".join([doc for doc, _ in docs])
        prompt = (
            f"You are a helpful travel assistant. Use the following context to answer the question.\n\n"
            f"Context:\n{context}\n\nQuestion: {query}\nAnswer:" 
        )
        # 4️⃣ Generate answer with the local LLM
        return self.llm.generate(prompt, max_tokens=max_tokens)

# ---------------------------------------------------------------------------
# Utility for bulk indexing a directory of plain‑text files
# ---------------------------------------------------------------------------
def index_documents_from_folder(folder: Path, store: FaissStore, embedder: MiniLMEmbedding):
    """Read all ``*.txt`` files from *folder*, chunk them, embed and add to ``store``.
    Simple line‑based chunking is used for demonstration – production code would
    employ more sophisticated token‑aware splitting.
    """
    docs = []
    for txt_path in folder.rglob("*.txt"):
        try:
            text = txt_path.read_text(encoding="utf-8")
            # Very naive chunking: split by double newline
            chunks = [c.strip() for c in text.split("\n\n") if c.strip()]
            docs.extend(chunks)
        except Exception as e:
            print(f"Failed to read {txt_path}: {e}")
    if not docs:
        return
    embeddings = embedder.embed(docs)
    store.add_documents(docs, embeddings)

# ---------------------------------------------------------------------------
# Example entry‑point (will not run during import)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    from reasoning import LocalLLM

    # Paths for persistence – located under the project root ``ai_engine``
    root = Path(__file__).parent
    index_path = root / "faiss.index"
    meta_path = root / "metadata.json"

    # Initialise components
    embedder = MiniLMEmbedding()
    store = FaissStore(dim=embedder.model.get_sentence_embedding_dimension(),
                      index_path=index_path,
                      metadata_path=meta_path)
    # If the index is empty, you can populate it from a folder of docs:
    # index_documents_from_folder(Path("../data/travel_docs"), store, embedder)

    model_path = os.getenv("MISTRAL_MODEL_PATH", "./models/mistral-7b-instruct.gguf")
    llm = LocalLLM(model_path=model_path)
    rag = RAGPipeline(llm=llm, embedding=embedder, store=store)

    # Simple REPL for quick testing
    while True:
        q = input("🗺️  Query (or 'exit'): ")
        if q.lower().strip() == "exit":
            break
        print(rag.answer(q))
