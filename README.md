1. Project Overview

This project demonstrates an end-to-end pipeline for:

Web Scraping – extracting textual data from a given webpage.

RAG Pipeline – indexing documents and enabling retrieval-based Q&A.

Streamlit UI – user-friendly interface for asking questions and retrieving answers.

2. Features

Scraper: Fetches and parses HTML content, extracts text, and stores attributes in JSON format.

RAG Pipeline:

Splits documents into chunks.

Embeds text using language models.

Retrieves relevant chunks for answering user queries.

Streamlit App: Interactive web UI to ask natural language questions and view results.

3. Project Structure
AI-ASSESSMENT-LINKEYE/
│
├── data/                     # Stores scraped/added documents
│   └── ticket_attributes.json
│
├── src/                      # Source code
│   ├── scraper.py            # Scrapes webpage and saves results
│   ├── rag_pipeline.py       # Retrieval-Augmented Generation pipeline
│   └── streamlit_app.py      # Streamlit user interface
│
├── requirements.txt          # Python dependencies
├── README.md                 # Project guide
└── Documentation.md          # Detailed documentation

4. Installation & Setup
Clone Repository
git clone https://github.com/Ankitha290603/AI-ASSESMENT-LINKEYE.git
cd AI-ASSESMENT-LINKEYE

Install Dependencies
pip install -r requirements.txt

5. Running the Project
(A) Run the Scraper
python src/scraper.py


(B) Run the RAG Pipeline
python src/rag_pipeline.py


Splits documents

Creates embeddings

Answers user queries

(C) Launch Streamlit UI
streamlit run src/streamlit_app.py


Open the local browser link (e.g., http://localhost:8501).

Ask any question about the documents.
