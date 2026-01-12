from __future__ import annotations
import json
import numpy as np
from sentence_transformers import SentenceTransformer

from .config import SETTINGS
from .vector_index import load_faiss_and_meta_streaming

def read_jsonl_lines(path, line_numbers):
    want = set(line_numbers)
    out = {}
    with open(path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            if i in want:
                out[i] = json.loads(line)
            if len(out) == len(want):
                break
    return [out[i] for i in line_numbers if i in out]

class Retriever:
    def __init__(self):
        self.model = SentenceTransformer(SETTINGS.embed_model_name)
        self.index, self.meta_path = load_faiss_and_meta_streaming()

    def search(self, question: str, top_k: int = SETTINGS.top_k):
        q = self.model.encode(
            [question],
            normalize_embeddings=True
        ).astype("float32")

        scores, ids = self.index.search(q, top_k)

        ids_list = [int(i) for i in ids[0] if i != -1]
        metas = read_jsonl_lines(self.meta_path, ids_list)

        results = []
        for score, meta in zip(scores[0], metas):
            meta["_score"] = float(score)
            results.append(meta)

        return results
