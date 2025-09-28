import streamlit as st
from langchain_community.vectorstores import FAISS
from langchain.embeddings.base import Embeddings
from langchain.schema import Document
import numpy as np
import os
import re

# -------------------
# Fake embeddings (offline)
# -------------------
class FakeEmbeddings(Embeddings):
    def embed_documents(self, texts):
        return [np.zeros(1) for _ in texts]
    def embed_query(self, text):
        return np.zeros(1)

embeddings = FakeEmbeddings()

# -------------------
# Example ticket documents
# -------------------
all_docs = [
    Document(page_content="id: 101\nstatus: Open\nassignee: Alice"),
    Document(page_content="id: 102\nstatus: Closed\nassignee: Bob"),
    Document(page_content="id: 103\nstatus: Pending\nassignee: Carol"),
]

# -------------------
# Create or load FAISS index
# -------------------
def create_index():
    faiss_index = FAISS.from_documents(all_docs, embeddings)
    faiss_index.save_local("faiss_index_folder")
    return faiss_index

if os.path.exists("faiss_index_folder/index.faiss"):
    faiss_index = FAISS.load_local(
        "faiss_index_folder",
        embeddings,
        allow_dangerous_deserialization=True
    )
else:
    faiss_index = create_index()

retriever = faiss_index.as_retriever(search_kwargs={"k": 3})

# -------------------
# Streamlit UI
# -------------------
st.title("Freshservice Ticket Retriever 📄")
st.write("Ask a question about Freshservice tickets:")

user_query = st.text_input("Your Question:")

if user_query:
    # --- Check for ticket ID in query ---
    ticket_id_match = re.search(r'\b\d+\b', user_query)
    ticket_id = ticket_id_match.group() if ticket_id_match else None

    with st.spinner("Fetching relevant ticket info..."):
        if ticket_id:
            # Filter directly from all_docs if ID found
            docs = [doc for doc in all_docs if f"id: {ticket_id}" in doc.page_content]
        else:
            # Use FAISS retriever as fallback
            docs = retriever.get_relevant_documents(user_query)

    if docs:
        st.write(f"**Found {len(docs)} relevant ticket(s):**")
        for i, doc in enumerate(docs, start=1):
            fields = doc.page_content.split("\n")
            st.write(f"**Ticket {i}:**")
            for field in fields:
                # Highlight the field name and value
                key_value = field.strip().split(":")
                if len(key_value) == 2:
                    st.markdown(f"- **{key_value[0].strip()}**: {key_value[1].strip()}")
                else:
                    st.write(f"- {field.strip()}")
            st.write("---")
    else:
        st.write("No relevant tickets found.")
