from src.rag_chain import RAGBot

QUESTIONS = [
    "Why are people unhappy with Credit Cards?",
    "What are the most common issues related to money transfers?",
    "Are there complaints suggesting fraud or unauthorized transactions? Summarize.",
    "What problems do users report about loan repayment or interest rates?",
    "Compare Credit Card vs Personal Loan complaints: what themes differ?",
    "What issues appear frequently in Savings Accounts (fees, access, closures, etc.)?",
    "What are customers saying about customer service responsiveness?",
    "Do complaints mention chargebacks, disputes, or billing errors? Summarize key patterns."
]

def short_source(hit: dict) -> str:
    txt = (hit.get("chunk_text") or hit.get("text") or "").replace("\n", " ")
    txt = (txt[:180] + "...") if len(txt) > 180 else txt
    return f"{hit.get('product_category')} | {hit.get('issue')} | {txt}"

if __name__ == "__main__":
    bot = RAGBot()  # change model name here if needed
    rows = []
    for q in QUESTIONS:
        ans, hits = bot.ask(q, top_k=5)
        src1 = short_source(hits[0]) if len(hits) > 0 else "N/A"
        src2 = short_source(hits[1]) if len(hits) > 1 else "N/A"
        rows.append((q, ans, src1 + "<br><br>" + src2))

    # Print Markdown table skeleton (you will add score + comments manually)
    print("| Question | Generated Answer | Retrieved Sources (2) | Quality (1-5) | Comments |")
    print("|---|---|---|---:|---|")
    for q, ans, srcs in rows:
        ans = ans.replace("\n", "<br>")
        print(f"| {q} | {ans} | {srcs} |  |  |")
