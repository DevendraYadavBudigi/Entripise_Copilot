from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

from config import GOOGLE_API_KEY


DATA_PATH = "data"
VECTOR_DB_PATH = "chroma_db"


# -----------------------------
# Load documents
# -----------------------------

loader = DirectoryLoader(
    DATA_PATH,
    glob="*.txt",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"}
)

documents = loader.load()

print("Loaded documents:", len(documents))


# -----------------------------
# Split documents
# -----------------------------

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

print("Created chunks:", len(chunks))


if not chunks:
    raise ValueError("No chunks were created. Check your data files.")


# -----------------------------
# Embedding model
# -----------------------------

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    google_api_key=GOOGLE_API_KEY
)


# -----------------------------
# Create Chroma
# -----------------------------

print("Creating vector database...")

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory=VECTOR_DB_PATH,
    collection_name="enterprise_knowledge"
)

print("Vector database created successfully.")
print("Count:", vector_store._collection.count())