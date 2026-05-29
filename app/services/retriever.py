from langchain_chroma import Chroma

from app.services.embeddings import embedding_model


db = Chroma(
    persist_directory="data/chroma",
    embedding_function=embedding_model
)


retriever = db.as_retriever(
    search_kwargs={"k": 3}
)
