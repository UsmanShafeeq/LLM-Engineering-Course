from langchain_community.document_loaders import TextLoader

# 📄 Load document
loader = TextLoader("data/file1.txt", encoding="utf-8")

# 📦 Load content
documents = loader.load()

# 🧠 Show loaded data
for doc in documents:
    print("\n📄 Document Content:\n")
    print(doc.page_content)

    print("\n📌 Metadata:\n")
    print(doc.metadata)
