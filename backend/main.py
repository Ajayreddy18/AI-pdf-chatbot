from fastapi import FastAPI, UploadFile, File
import shutil
import os
from rag_pipeline import create_vectorstore, query_vectorstore
vectorstore = None
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


UPLOAD_DIR = "data"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def home():
    return {"message": "AI Support Agent Running 🚀"}


@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    global vectorstore

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 🔥 Create vector DB
    vectorstore = create_vectorstore(file_path)

    return {"message": "PDF processed successfully"}
from pydantic import BaseModel

class QueryRequest(BaseModel):
    query: str

@app.post("/chat/")
def chat(request: QueryRequest):
    if vectorstore is None:
        return {"error": "Upload PDF first"}

    result = query_vectorstore(vectorstore, request.query)

    return result