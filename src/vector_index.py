from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import faiss
import pyarrow.parquet as pq

from .config import SETTINGS

META_JSONL = "metadata.jsonl"
FAISS_INDEX = "index.faiss"

def _ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)

def build_faiss_from_parquet_streaming(
    parquet_path: Path = SETTINGS.embeddings_parquet,
    out_dir: Path = SETTINGS.faiss_dir,
    batch_size: int = 10_000,
) -> None:
    """
    Handles BOTH parquet layouts:
    A) pandas-style: columns = [id, document, embedding, metadata(dict)]
    B) physical-style: columns = [id, document, element(embedding), chunk_index, company, ...]
    """
    _ensure_dir(out_dir)
    pf = pq.ParquetFile(parquet_path)

    meta_path = out_dir / META_JSONL
    if meta_path.exists():
        meta_path.unlink()

    # Peek first batch to detect layout (IMPORTANT)
    first = next(pf.iter_batches(batch_size=2))
    df0 = first.to_pandas()
    cols0 = set(df0.columns)

    if {"id", "document", "embedding", "metadata"}.issubset(cols0):
        mode = "pandas"
        emb_col = "embedding"
        has_metadata_dict = True
        print("[INFO] Detected layout: id/document/embedding/metadata(dict)")
    elif {"id", "document", "element"}.issubset(cols0):
        mode = "physical"
        emb_col = "element"
        has_metadata_dict = False
        print("[INFO] Detected layout: id/document/element + flattened metadata columns")
    else:
        raise ValueError(f"Unknown parquet layout. First-batch columns: {df0.columns.tolist()}")

    # Build index incrementally
    index = None
    total = 0

    with meta_path.open("a", encoding="utf-8") as fmeta:
        # Re-iterate from start
        for batch in pf.iter_batches(batch_size=batch_size):
            df = batch.to_pandas()

            # Embeddings
            emb = np.vstack(df[emb_col].to_numpy()).astype("float32")
            faiss.normalize_L2(emb)

            if index is None:
                dim = emb.shape[1]
                index = faiss.IndexFlatIP(dim)

            index.add(emb)

            # Save metadata jsonl (NO embeddings)
            if has_metadata_dict:
                # metadata dict is inside a column
                for _, row in df.iterrows():
                    rec = {"id": row["id"], "document": row["document"]}
                    md = row["metadata"] or {}
                    if isinstance(md, dict):
                        rec.update(md)
                    else:
                        rec["metadata"] = md
                    fmeta.write(json.dumps(rec, ensure_ascii=False) + "\n")
            else:
                # metadata already flattened into columns
                drop_cols = {emb_col}
                for _, row in df.drop(columns=list(drop_cols), errors="ignore").iterrows():
                    rec = row.to_dict()
                    fmeta.write(json.dumps(rec, ensure_ascii=False) + "\n")

            total += len(df)
            print(f"Indexed so far: {total}")

    faiss.write_index(index, str(out_dir / FAISS_INDEX))
    print(f"[OK] Finished. Total vectors indexed: {index.ntotal}, dim={index.d}")
    print(f"FAISS saved: {out_dir / FAISS_INDEX}")
    print(f"Metadata saved: {out_dir / META_JSONL}")

def load_faiss_and_meta_streaming(out_dir: Path = SETTINGS.faiss_dir):
    idx_path = out_dir / FAISS_INDEX
    meta_path = out_dir / META_JSONL
    if not idx_path.exists() or not meta_path.exists():
        raise FileNotFoundError(f"Missing {idx_path} or {meta_path}. Build the index first.")
    index = faiss.read_index(str(idx_path))
    return index, meta_path
