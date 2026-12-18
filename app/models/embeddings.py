import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class EmbeddingModel:
    def __init__(self, index_path="faiss_index/index.faiss", meta_path="faiss_index/meta.pkl"):
        self.index_path = index_path
        self.meta_path = meta_path
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.dim = 384  # Dimension for all-MiniLM-L6-v2
        self.index = None
        self.documents = []
        self._load_index()

    def _load_index(self):
        if os.path.exists(self.index_path) and os.path.exists(self.meta_path):
            self.index = faiss.read_index(self.index_path)
            with open(self.meta_path, "rb") as f:
                self.documents = pickle.load(f)
        else:
            self.index = faiss.IndexFlatL2(self.dim)
            self.documents = []

    def _save_index(self):
        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        faiss.write_index(self.index, self.index_path)
        with open(self.meta_path, "wb") as f:
            pickle.dump(self.documents, f)

    def get_embedding(self, text):
        return self.model.encode(text).tolist()

    def add_documents(self, texts, metadata=None):
        chunks = [t["text"] if isinstance(t, dict) and "text" in t else t for t in texts]
        embeddings = self.model.encode(chunks)
        self.index.add(np.array(embeddings).astype("float32"))
        for chunk in chunks:
            self.documents.append({"text": chunk, "metadata": metadata})
        self._save_index()

    def search(self, query, top_k=5):
        if len(self.documents) == 0:
            return []
        q_emb = np.array([self.get_embedding(query)]).astype("float32")
        actual_k = min(top_k, len(self.documents))
        D, I = self.index.search(q_emb, actual_k)
        return [self.documents[idx] for idx in I[0] if 0 <= idx < len(self.documents)]

    def get_all_documents(self):
        return self.documents