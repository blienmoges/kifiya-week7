from src.retriever import Retriever

def test_retriever_returns_results():
    r = Retriever()
    results = r.search("credit card billing issue", top_k=3)
    assert isinstance(results, list)
