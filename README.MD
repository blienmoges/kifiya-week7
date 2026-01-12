Intelligent Complaint Analysis for Financial Services
A Retrieval-Augmented Generation (RAG) Chatbot for Actionable Customer Insights
📌 Project Overview

CrediTrust Financial is a fast-growing, mobile-first digital finance company operating across East Africa. With over 500,000 users and multiple financial products, the company receives thousands of customer complaints every month through various channels.

These complaints contain valuable signals about product issues, fraud, customer experience, and compliance risks. However, they are largely unstructured, noisy, and difficult to analyze at scale.

This project builds an internal AI-powered complaint analysis chatbot using Retrieval-Augmented Generation (RAG). The system enables non-technical stakeholders (Product Managers, Support, and Compliance teams) to ask natural-language questions and receive concise, evidence-backed answers grounded in real customer complaints.

🎯 Business Objectives

The chatbot is designed to help CrediTrust:

Reduce the time required to identify emerging complaint trends from days to minutes

Empower non-technical teams to analyze complaints without relying on data analysts

Proactively detect risks such as fraud, recurring product issues, or regulatory concerns

Improve visibility into customer pain points across multiple financial products

Primary users: Product Managers, Customer Support, Compliance & Risk teams, and Executives.

🧠 Solution Architecture

The system follows a Retrieval-Augmented Generation (RAG) design, combining semantic search with grounded text generation.

1. Semantic Retrieval

Complaint narratives are embedded using a sentence-transformer model (all-MiniLM-L6-v2)

A FAISS vector database enables fast similarity search over millions of complaint text chunks

2. Context-Grounded Generation

The most relevant complaint excerpts are retrieved for each user query

A Large Language Model (LLM) generates analytical responses strictly using the retrieved context

3. Explainability & Trust

Retrieved complaint excerpts are displayed alongside each answer

Users can verify insights and trace conclusions back to original complaints

🗂️ Dataset

This project uses real complaint data from the Consumer Financial Protection Bureau (CFPB), including:

Free-text consumer complaint narratives

Product categories (Credit Cards, Personal Loans, Savings Accounts, Money Transfers)

Issue and sub-issue labels

Company and geographic metadata

To ensure feasibility and learning efficiency:

Tasks 1–2: A stratified sample is used for EDA, preprocessing, chunking, and embedding

Tasks 3–4: A pre-built embedding dataset (~1.37M chunks) is used for full-scale retrieval and UI development

🏗️ Project Structure
rag-complaint-chatbot/
│
├── notebooks/              # EDA & preprocessing notebooks
│
├── src/                    # Core application logic
│   ├── ingest.py
│   ├── vector_index.py
│   ├── retriever.py
│   ├── rag_chain.py
│   └── config.py
│
├── tests/                  # Unit tests
│
├── app.py                  # Gradio chat interface
├── requirements.txt
├── README.md
└── .gitignore


Note: Raw data and vector store files are excluded from version control due to size.

✅ Implemented Tasks
✔️ Task 1: Exploratory Data Analysis & Preprocessing

Analyzed complaint distribution across product categories

Examined narrative length distributions and missing data

Filtered complaints to target financial products

Cleaned and normalized complaint text for embedding

✔️ Task 2: Chunking, Embedding & Vector Indexing

Created a stratified complaint sample

Implemented text chunking with overlap

Generated embeddings using all-MiniLM-L6-v2

Built and persisted a FAISS vector index with metadata

✔️ Task 3: RAG Pipeline & Evaluation

Loaded the full pre-built embedding dataset

Implemented query embedding and semantic retrieval (top-k)

Designed a robust analyst-oriented prompt

Conducted qualitative evaluation using representative business questions

✔️ Task 4: Interactive Chat Interface

Built a Gradio-based web interface

Displays AI-generated answers with supporting complaint sources

Designed for usability by non-technical internal stakeholders

🚀 How to Run the Application
1️⃣ Install dependencies
pip install -r requirements.txt

2️⃣ Build or load the vector index
python -m src.build_index

3️⃣ Launch the chatbot
python app.py


Open the local Gradio URL displayed in the terminal.

📊 Example Questions

Why are people unhappy with Credit Cards?

What fraud signals appear most often in complaints?

What are common issues with money transfers?

Compare complaints between Credit Cards and Personal Loans.

🧩 Key Learnings

RAG systems significantly improve factual grounding compared to standalone LLMs

Metadata-aware retrieval is essential for multi-product analysis

Streaming large embedding datasets requires careful memory management

Displaying sources substantially increases user trust and adoption

🔮 Future Improvements

Add product and date filters in the UI

Implement response streaming for improved UX

Add quantitative evaluation metrics (e.g., recall@k)

Deploy the system as an internal analytics service

👥 Team & Acknowledgements

Facilitators:
Kerod · Mahbubah · Filimon · Smegnsh

Built as part of the Intelligent Complaint Analysis Challenge.

🔧 WHAT TO IMPROVE (Based on Reviewer Feedback)

Your feedback says the system is technically strong. These improvements push it into production-ready territory.

1️⃣ Collaborative Git Workflow (Important)

What’s missing:

Evidence of feature branches / pull requests

What to do (lightweight):

Add a short section to README:

## Development Workflow
This project follows a feature-branch workflow, with changes merged into the `main` branch via pull requests to support collaboration, review, and safe iteration.


(Optional but powerful)

Create 1 small PR (e.g., error handling or README improvement) and merge it

2️⃣ Defensive Error Handling (High Impact, Easy Fix)

Add guards for:

Empty user queries

No retrieved documents

Retrieval or generation failures

Example (RAG layer):

if not hits:
    return "No relevant complaints were found for this query.", []


Why this matters:
Signals production readiness and robustness.

3️⃣ Optional: Add “Production Considerations” Section
## Production Considerations
- Defensive error handling for retrieval and generation
- Graceful handling of empty or low-confidence results
- Vector store excluded from version control for scalability
- UI designed for non-technical users
