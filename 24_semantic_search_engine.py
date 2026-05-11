import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 🧠 Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

print("\n🔎 Semantic Search Engine Started\n")

# =========================
# 📄 KNOWLEDGE BASE
# =========================

documents = [
    "Artificial Intelligence is changing the world",
    "Machine Learning is used in data science",
    "Deep Learning uses neural networks",
    "Python is popular for AI development",
    "Docker helps in containerization",
    "Kubernetes manages containers at scale",
    "DevOps automates software deployment",
    "AI jobs are growing rapidly in tech industry",
]

# =========================
# 🔢 CREATE EMBEDDINGS
# =========================

embeddings = model.encode(documents)
embeddings = np.array(embeddings).astype("float32")

# =========================
# 🧠 CREATE FAISS INDEX
# =========================

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

print("✅ Search Engine Ready with", len(documents), "documents\n")

# =========================
# 🔎 SEARCH LOOP
# =========================

while True:

    query = input("Enter search query (or type 'exit'): ")

    if query.lower() == "exit":
        break

    # 🔢 Convert query → vector
    query_vector = model.encode([query]).astype("float32")

    # 🔍 Search similar results
    distances, indices = index.search(query_vector, 3)

    print("\n📌 Top Results:\n")

    for i in indices[0]:
        print("➡", documents[i])

    print("\n" + "-" * 50 + "\n")
