from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA

print("\n🚀 RAG Pipeline Project Started\n")

# =========================
# 📄 1. LOAD DOCUMENT
# =========================

loader = TextLoader("data/rag_data.txt", encoding="utf-8")
documents = loader.load()

# =========================
# ✂️ 2. SPLIT TEXT
# =========================

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)

chunks = splitter.split_documents(documents)

# =========================
# 🔢 3. CREATE EMBEDDINGS
# =========================

embedding_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# =========================
# 🗄️ 4. VECTOR DATABASE (CHROMA)
# =========================

vector_db = Chroma.from_documents(
    documents=chunks, embedding=embedding_model, persist_directory="./chroma_rag_db"
)

# =========================
# 🤖 5. LOAD LOCAL LLM
# =========================

llm = Ollama(model="phi3")

# =========================
# 🔗 6. CREATE RAG CHAIN
# =========================

qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=vector_db.as_retriever())

print("\n✅ RAG System Ready!\n")

# =========================
# 🔎 7. CHAT LOOP
# =========================

while True:

    query = input("Ask question (type exit to stop): ")

    if query.lower() == "exit":
        break

    result = qa_chain.run(query)

    print("\n🤖 Answer:\n", result)
    print("\n" + "-" * 50 + "\n")
