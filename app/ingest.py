from app.services.pdf_loader import load_pdf
from app.services.chunker import split_text
from app.services.vector_store import create_vector_store


def ingest(path):

    text = load_pdf(path)

    docs = split_text(text)

    create_vector_store(docs)

    print("PDF ingested successfully")
