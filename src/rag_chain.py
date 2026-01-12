from __future__ import annotations
from transformers import pipeline
from .retriever import Retriever

SYSTEM_PROMPT = """You are a financial analyst assistant for CrediTrust Financial.
Answer questions about customer complaints using ONLY the provided complaint excerpts.
If the excerpts do not contain enough information, say: "I don't have enough information in the retrieved complaints to answer that."
Be concise, structured, and practical. When possible, summarize themes and mention product/category patterns.

Complaint Excerpts:
{context}

Question: {question}

Answer:
"""


class RAGBot:
    def __init__(self, llm_name: str = "mistralai/Mistral-7B-Instruct-v0.2"):
        self.retriever = Retriever()
        # You can switch model to a smaller one if your machine is limited.
        self.generator = pipeline(
            "text-generation",
            model=llm_name,
            device_map="auto",
            max_new_tokens=350,
            do_sample=False,
        )

    def ask(self, question: str, top_k: int = 5):
        hits = self.retriever.search(question, top_k=top_k)
        if not hits:
            print (
                "I couldn’t find relevant complaint data to answer this question. "
                "Please try rephrasing or broadening your query.",
                []
            )

        # Build context with metadata to keep answers grounded
        context_blocks = []
        for h in hits:
            chunk = h.get("chunk_text") or h.get("text") or ""
            meta_line = (
                f"[product_category={h.get('product_category')}, product={h.get('product')}, "
                f"issue={h.get('issue')}, company={h.get('company')}, date_received={h.get('date_received')}, "
                f"complaint_id={h.get('complaint_id')}, score={h.get('_score'):.3f}]"
            )
            context_blocks.append(meta_line + "\n" + chunk.strip())

        context = "\n\n---\n\n".join(context_blocks)
        prompt = SYSTEM_PROMPT.format(context=context, question=question)

        out = self.generator(prompt)[0]["generated_text"]
        # For some models pipeline returns prompt+completion; strip prompt if needed:
        answer = out[len(prompt):].strip() if out.startswith(prompt) else out.strip()

        return answer, hits
   
