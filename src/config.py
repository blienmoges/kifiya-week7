from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Settings:
    embeddings_parquet: Path = Path("data/processed/complaint_embeddings.parquet")
    faiss_dir: Path = Path("vector_store/faiss_full")
    embed_model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    top_k: int = 5

SETTINGS = Settings()
