Freshservice Ticket Retriever – AI Intern Assessment
Introduction

This project is part of the Artificial Intelligence Intern application. It demonstrates skills in:

Web scraping

Working with APIs

Building a system to answer questions based on scraped data

The system scrapes the Freshservice API documentation and allows users to query ticket-related data.

Problem Statement

Scrape data from the Freshservice API (primary target: Ticket Attributes
)

Answer user questions based on the scraped data using a retrieval system

Features

Web Scraping (scraper.py)

Fetches ticket details (ID, status, assignee, priority, description, requester, created/updated date)

Handles multiple tickets and outputs structured data

RAG Pipeline (rag_pipeline.py)

Builds a vector store from scraped data

Supports user queries and returns relevant ticket information

Handles both specific queries (e.g., ticket by ID) and general queries (e.g., “high priority tickets”)

Local Embeddings / LLM Workaround

The project description mentions using an LLM

OpenAI API could not be used due to API key restrictions

Instead, SentenceTransformerEmbeddings (HuggingFace) is used to simulate LLM-based retrieval

This approach ensures relevant answers without requiring an active OpenAI API key

User Interface (ui.py) – Optional

Simple Streamlit interface for interactive queries

Displays ticket details based on user input

Example Usage

Run scraper:

python src/scraper.py


Run RAG pipeline:

python src/rag_pipeline.py


Run Streamlit UI:

streamlit run src/ui.py


Sample Query:

Your Question: status of ticket 101?


Answer:

id: 101
status: Open
assignee: Alice
priority: Medium
subject: Cannot reset password
description: User is unable to reset their password via the portal
requester: John
created_at: 2025-09-25
updated_at: 2025-09-26


Notes

The LLM integration is simulated via local embeddings due to API key constraints.

Confidence scores and citations are optional; the system focuses on returning relevant ticket information.

UI is optional but included for easier demonstration.

Deliverables

Full codebase in GitHub repository

Video explanation of the project

Documentation (this README)

Google Drive link with code, video, and documentation
