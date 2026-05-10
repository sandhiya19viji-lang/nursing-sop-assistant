from fastapi import FastAPI
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import CharacterTextSplitter

app = FastAPI()

# Read SOP text file
with open("data/nursing.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Split text
splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

docs = splitter.create_documents([text])

# Create embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create vector database
db = FAISS.from_documents(docs, embeddings)

# Home API
@app.get("/")
def home():
    return {"message": "Backend running successfully"}

# Question answering API
@app.get("/ask")
def ask(q: str):

    results = db.similarity_search(q, k=1)

    if results:
        return {
            "answer": results[0].page_content,
            "source": "nursing.txt"
        }

    return {
        "answer": "No relevant SOP found",
        "source": ""
    }