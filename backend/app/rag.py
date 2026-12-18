"""Small local FAISS RAG index over the bundled synthetic policy documents."""
from pathlib import Path
from functools import lru_cache
import numpy as np

DOCS_DIR = Path(__file__).resolve().parents[2] / "data" / "policies"

class PolicyRetriever:
    def __init__(self):
        self.chunks = []
        self.model = None
        self.index = None
        try:
            from sentence_transformers import SentenceTransformer
            import faiss
            for path in sorted(DOCS_DIR.glob("*.md")):
                text = path.read_text(encoding="utf-8")
                for i, paragraph in enumerate(p for p in text.split("\n\n") if p.strip()):
                    self.chunks.append({"text": paragraph.strip(), "source": path.name, "chunk": i + 1})
            if self.chunks:
                self.model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
                vectors = self.model.encode([c["text"] for c in self.chunks], normalize_embeddings=True)
                self.index = faiss.IndexFlatIP(vectors.shape[1])
                self.index.add(np.asarray(vectors, dtype="float32"))
        except Exception as exc:
            # Fail closed for retrieval; API remains available and explains setup issue.
            self.error = str(exc)

    def search(self, query: str, k: int = 3):
        if self.index is None:
            return []
        vector = self.model.encode([query], normalize_embeddings=True)
        scores, ids = self.index.search(np.asarray(vector, dtype="float32"), min(k, len(self.chunks)))
        return [{**self.chunks[int(i)], "score": float(s)} for s, i in zip(scores[0], ids[0]) if i >= 0]

@lru_cache(maxsize=1)
def get_retriever():
    return PolicyRetriever()
