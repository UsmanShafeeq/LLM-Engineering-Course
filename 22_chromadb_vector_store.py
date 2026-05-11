import chromadb
from sentence_transformers import SentenceTransformer

# 🧠 Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 🗄️ Create / connect ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

# 📦 Create collection (like a table in DB)
collection = client.get_or_create_collection(name="my_knowledge_base")

print("\n🧠 ChromaDB Vector Store Started\n")

# =========================
# 1️⃣ ADD DATA TO VECTOR DB
# =========================

documents = [
    "Artificial Intelligence is changing the world",
    "Machine Learning is a subset of AI",
    "Deep Learning uses neural networks",
    "Python is popular for AI development",
    "Docker is used for containerization in DevOps",
]

for i, doc in enumerate(documents):

    # 🔢 Convert text → vector
    embedding = model.encode(doc).tolist()

    # 📦 Store in ChromaDB
    collection.add(ids=[str(i)], documents=[doc], embeddings=[embedding])

print("\n✅ Data Stored Successfully in Vector DB\n")

# =========================
# 2️⃣ SEARCH QUERY
# =========================

query = input("🔎 Enter your search query: ")

# 🔢 Convert query → vector
query_embedding = model.encode(query).tolist()

# 🔍 Search similar documents
results = collection.query(query_embeddings=[query_embedding], n_results=3)

# =========================
# 3️⃣ DISPLAY RESULTS
# =========================

print("\n📌 Top Matching Results:\n")

for doc in results["documents"][0]:
    print("➡", doc)
