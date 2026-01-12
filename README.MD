Intelligent Complaint Analysis for Financial Services
A Retrieval-Augmented Generation (RAG) Chatbot for Actionable Customer Insights
📌 Project Overview

CrediTrust Financial is a fast-growing, mobile-first digital finance company operating across East Africa. With over 500,000 users and multiple financial products, the company receives thousands of customer complaints every month through various channels.

These complaints contain valuable signals about product issues, fraud, customer experience, and compliance risks—but they are unstructured, noisy, and difficult to analyze at scale.

This project builds an internal AI-powered complaint analysis chatbot using Retrieval-Augmented Generation (RAG). The system enables non-technical stakeholders (Product Managers, Support, Compliance) to ask natural-language questions and receive evidence-backed, synthesized answers grounded in real customer complaints.

🎯 Business Objectives

The chatbot is designed to help CrediTrust:

Reduce the time required to identify emerging complaint trends from days to minutes

Empower non-technical teams to analyze complaints without data analysts

Proactively detect risks such as fraud, recurring product issues, or regulatory concerns

Improve visibility into customer pain points across financial products

Key internal users include Product Managers, Customer Support teams, Compliance & Risk teams, and Executives.

🧠 Solution Approach

We implement a Retrieval-Augmented Generation (RAG) architecture that combines:

Semantic Retrieval

Customer complaint narratives are embedded using a sentence-transformer model

A vector database (FAISS) enables fast similarity search over millions of complaint chunks

Context-Grounded Generation

Relevant complaint excerpts are retrieved for a user’s query

A Large Language Model (LLM) generates concise, analytical answers using only retrieved context

Explainability & Trust

Retrieved complaint excerpts are displayed alongside answers

Users can verify claims and trace insights back to real customer feedback

🗂️ Dataset

This project uses real complaint data from the Consumer Financial Protection Bureau (CFPB), including:

Free-text consumer complaint narratives

Product categories (Credit Cards, Personal Loans, Savings Accounts, Money Transfers)

Issue and sub-issue labels

Company and geographic metadata

To ensure feasibility:

Task 1–2 use a stratified sample for EDA, chunking, and embedding

Task 3–4 use a pre-built embedding dataset (~1.37M chunks) provided by the challenge

🏗️ Project Structure
rag-complaint-chatbot/
│
├── data/                   # Ignored in Git (raw & processed data)
├── vector_store/           # Ignored in Git (FAISS index)
│
├── notebooks/              # EDA & preprocessing notebooks
│   └── README.md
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

✅ Implemented Tasks
✔️ Task 1: Exploratory Data Analysis & Preprocessing

Analyzed complaint distribution across products

Examined narrative lengths and missing data

Filtered complaints to target financial products

Cleaned and normalized text narratives

✔️ Task 2: Chunking, Embedding & Vector Indexing

Created a stratified sample of complaints

Implemented text chunking with overlap

Embedded chunks using all-MiniLM-L6-v2

Built and persisted a FAISS vector index with metadata

✔️ Task 3: RAG Pipeline & Evaluation

Loaded the full pre-built embedding dataset

Implemented query embedding + similarity search

Designed a robust, analyst-focused prompt

Evaluated responses using qualitative test questions

✔️ Task 4: Interactive Chat Interface

Built a Gradio-based UI for natural-language querying

Displays AI answers and supporting complaint sources

Designed for non-technical internal users

🚀 How to Run the Application
1️⃣ Install dependencies
pip install -r requirements.txt

2️⃣ Build or load the vector index

(Using the provided pre-built embeddings)

python -m src.build_index

3️⃣ Launch the chatbot
python app.py


Open the local Gradio URL shown in the terminal.

📊 Example Questions

Why are people unhappy with Credit Cards?

What fraud signals appear most often in complaints?

What are common issues with money transfers?

Compare complaints between Credit Cards and Personal Loans.

🧩 Key Learnings

RAG systems significantly improve factual grounding compared to vanilla LLMs

Metadata-aware retrieval is crucial for multi-product analysis

Streaming large embedding datasets requires careful memory management

Showing sources greatly increases user trust and adoption

🔮 Future Improvements

Add product and date filters in the UI

Implement response streaming

Add quantitative evaluation metrics (e.g., recall@k)

Deploy as an internal web service

👥 Team & Acknowledgements

Facilitators:
Kerod · Mahbubah · Filimon · Smegnsh

Built as part of the Intelligent Complaint Analysis Challenge.