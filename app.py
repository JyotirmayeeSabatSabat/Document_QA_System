from fastapi import FastAPI
from pydantic import BaseModel
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

app = FastAPI()

DB_FOLDER = "chroma_db"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma(
    persist_directory=DB_FOLDER,
    embedding_function=embeddings
)

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {
        "message": "Document Q&A System is running"
    }

@app.post("/issue")
def ask_question(request: QuestionRequest):

    results = vectorstore.similarity_search(
        request.question,
        k=3
    )
    if not results:
        return {
            "answer": "INSUFFICIENT INFORMATION PROVIDED.",
            "sources": []
        }

    answer_context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    sources = []

    for doc in results:
        sources.append(doc.metadata)

    return {
        "question": request.question,
        "answer": answer_context,
        "sources": sources
    }
