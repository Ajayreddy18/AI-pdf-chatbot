from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
chat_history=[]

def create_vectorstore(file_path):
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    splitter = CharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )
    docs = splitter.split_documents(documents)

    embeddings = OllamaEmbeddings(model="tinyllama")

    vectorstore = Chroma.from_documents(docs, embeddings)

    return vectorstore




def query_vectorstore(vectorstore, query):
    global chat_history

    llm = Ollama(model="tinyllama", temperature=0)

    docs = vectorstore.similarity_search(query, k=5)

    context = ""
    sources = []

    for doc in docs:
        context += f"\n(Page {doc.metadata.get('page', 'N/A')}):\n{doc.page_content}\n"
        sources.append(doc.metadata.get("page", "N/A"))

    history_text = "\n".join(chat_history[-5:])

    prompt = f"""
You are a strict AI assistant.

Conversation history:
{history_text}

Rules:
- Answer ONLY using the context
- Do NOT make up information
- If not found, say "I don't know"

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    chat_history.append(f"Q: {query}")
    chat_history.append(f"A: {response}")

    return {
        "answer": response,
        "sources": list(set(sources))
    }