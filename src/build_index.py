from src.vector_index import build_faiss_from_parquet_streaming

if __name__ == "__main__":
    build_faiss_from_parquet_streaming(batch_size=10_000)
