from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from app.config import GOOGLE_API_KEY


VECTOR_DB_PATH = "chroma_db"


embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    google_api_key=GOOGLE_API_KEY
)


vector_store = Chroma(
    persist_directory=VECTOR_DB_PATH,
    embedding_function=embeddings
)


retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)


def retrieve_documents(query: str):

    documents = retriever.invoke(query)

    return documents