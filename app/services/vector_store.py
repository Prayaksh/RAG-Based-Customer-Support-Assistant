from langchain_chroma import Chroma

from app.services.embeddings import embedding_model


def create_vector_store(documents):

    db = Chroma.from_documents(
        documents,
        embedding_model,
        persist_directory="data/chroma"
    )

    return db
