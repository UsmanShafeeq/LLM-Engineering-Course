from sentence_transformers import SentenceTransformer
import numpy as np

# 🧠 Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

print("\n🧠 Embedding Generator Started\n")

# 👤 User input
text = input("Enter text: ")

# 🔢 Convert text to vector
embedding = model.encode(text)

# 📊 Output
print("\n📌 Original Text:\n", text)

print("\n🧠 Embedding Vector (first 10 values):\n")
print(embedding[:10])

print("\n📏 Vector Size:", len(embedding))
