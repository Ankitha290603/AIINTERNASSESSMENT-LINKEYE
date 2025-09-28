# rag_pipeline.py

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.schema import Document
import scraper

# ----------------------------
# Build vector store
# ----------------------------
def build_vectorstore():
    tickets = scraper.get_tickets()
    if not tickets:
        print("❌ No tickets found!")
        return None, []

    docs = [Document(page_content="\n".join(f"{k}: {v}" for k, v in t.items()))
            for t in tickets]

    print(f"🔍 {len(docs)} ticket documents created.")

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(docs, embeddings)
    return vectorstore, tickets

# ----------------------------
# Pretty-print ticket
# ----------------------------
def print_ticket(ticket_doc):
    lines = ticket_doc.page_content.split("\n")
    for line in lines:
        print(line)
    print("-" * 50)

# ----------------------------
# Main interactive loop
# ----------------------------
def main():
    vectorstore, tickets = build_vectorstore()
    if not vectorstore:
        return

    retriever = vectorstore.as_retriever()

    print("\n📝 Ask questions about Freshservice tickets (type 'exit' to quit)")
    while True:
        query = input("Your Question: ")
        if query.lower() in ["exit", "quit"]:
            print("👋 Exiting RAG pipeline.")
            break

        # Step 1: Detect if query mentions a ticket ID
        ticket_id = None
        for word in query.split():
            if word.isdigit():
                ticket_id = word
                break

        # Step 2: Exact ticket ID match
        if ticket_id:
            matching_ticket = None
            for t in tickets:
                if str(t["id"]) == ticket_id:
                    matching_ticket = t
                    break
            if matching_ticket:
                print("\nAnswer:")
                for k, v in matching_ticket.items():
                    print(f"{k}: {v}")
                print("-" * 50)
            else:
                print("\nAnswer:\nTicket not found.")
        else:
            # Step 3: Use FAISS similarity for general queries (limit top 3)
            relevant_docs = retriever.get_relevant_documents(query)[:3]
            if not relevant_docs:
                print("\nAnswer:\nNo matching tickets found.")
            else:
                print("\nAnswer:")
                for doc in relevant_docs:
                    print_ticket(doc)

if __name__ == "__main__":
    main()
