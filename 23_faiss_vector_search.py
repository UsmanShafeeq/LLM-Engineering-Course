import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 🧠 Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

print("\n🚀 FAISS Vector Search System Started\n")

# =========================
# 1️⃣ SAMPLE DATA
# =========================

documents = [
    "Artificial Intelligence is changing the world",
    "Machine Learning is part of AI",
    "Deep Learning uses neural networks",
    "Python is widely used in AI",
    "Docker is important for DevOps",
    "Kubernetes manages containers",
]

# =========================
# 2️⃣ CREATE EMBEDDINGS
# =========================

embeddings = model.encode(documents)

# Convert to numpy float32 (FAISS requirement)
embeddings = np.array(embeddings).astype("float32")

# =========================
# 3️⃣ CREATE FAISS INDEX
# =========================

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

# Add vectors to index
index.add(embeddings)

print("✅ FAISS index created with", index.ntotal, "documents")

# =========================
# 4️⃣ USER QUERY
# =========================

query = input("\n🔎 Enter search query: ")

query_vector = model.encode([query]).astype("float32")

# =========================
# 5️⃣ SEARCH SIMILARITY
# =========================

k = 3  # top results

distances, indices = index.search(query_vector, k)

# =========================
# 6️⃣ DISPLAY RESULTS
# =========================

print("\n📌 Top Matching Results:\n")

for i in indices[0]:
    print("➡", documents[i])
