AI PDF Chatbot (Local RAG System)

Overview

This project is a fully local AI-powered PDF chatbot that allows users to upload documents and ask questions about them.

Features

* Chat with PDF documents
* Retrieval-Augmented Generation (RAG)
* Source citation (page numbers)
* Chat UI interface
* Fully offline (no API keys required)

Tech Stack

* FastAPI
* LangChain
* ChromaDB
* Ollama (TinyLlama)
* HTML/CSS/JavaScript

Setup Instructions
1. Install dependencies

pip install -r requirements.txt

2. Run Ollama

ollama run tinyllama

3. Start backend

python -m uvicorn main:app

4. Start frontend

cd frontend
python -m http.server 5500

5. Open in browser

http://127.0.0.1:5500/index.html

Note:

This project runs completely locally without using any external APIs.


