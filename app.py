import gradio as gr
from src.rag_chain import RAGBot

bot = RAGBot()  # if your class requires model name, pass it here

def format_sources(hits):
    if not hits:
        return "No sources retrieved."

    lines = []
    for i, h in enumerate(hits, start=1):
        doc = (h.get("document") or "").strip().replace("\n", " ")
        excerpt = doc[:450] + ("..." if len(doc) > 450 else "")

        lines.append(
            f"### Source {i}\n"
            f"- **product_category:** {h.get('product_category')}\n"
            f"- **product:** {h.get('product')}\n"
            f"- **issue:** {h.get('issue')}\n"
            f"- **sub_issue:** {h.get('sub_issue')}\n"
            f"- **company:** {h.get('company')}\n"
            f"- **state:** {h.get('state')}\n"
            f"- **date_received:** {h.get('date_received')}\n"
            f"- **complaint_id:** {h.get('complaint_id')}\n"
            f"- **score:** {h.get('_score'):.4f}\n\n"
            f"> {excerpt}\n"
        )

    return "\n\n".join(lines)

def ask(question, top_k):
    question = (question or "").strip()
    
    if not question:
        return "Please type a question.", "—"

    answer, hits = bot.ask(question, top_k=int(top_k))
    sources_md = format_sources(hits)
    return answer, sources_md

with gr.Blocks(title="CrediTrust Complaint RAG Chatbot") as demo:
    gr.Markdown(
        "# Intelligent Complaint Analysis (RAG)\n"
        "Ask questions about customer complaints. The assistant answers using retrieved complaint excerpts.\n"
        "**Tip:** Try: *Why are people unhappy with credit cards?* or *What fraud signals appear in complaints?*"
    )

    with gr.Row():
        question = gr.Textbox(
            label="Your question",
            placeholder="e.g., Why are people unhappy with Credit Cards?",
            lines=2
        )

    with gr.Row():
        top_k = gr.Slider(1, 10, value=5, step=1, label="Top-K sources to retrieve")
        ask_btn = gr.Button("Ask", variant="primary")
        clear_btn = gr.Button("Clear")

    answer_out = gr.Markdown("Answer will appear here.")
    sources_out = gr.Markdown("Sources will appear here.")

    ask_btn.click(fn=ask, inputs=[question, top_k], outputs=[answer_out, sources_out])
    question.submit(fn=ask, inputs=[question, top_k], outputs=[answer_out, sources_out])

    clear_btn.click(fn=lambda: ("", "Answer will appear here.", "Sources will appear here."),
                    inputs=[],
                    outputs=[question, answer_out, sources_out])

if __name__ == "__main__":
    demo.launch()
