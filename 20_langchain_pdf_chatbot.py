from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.llms import Ollama
from langchain.chains.question_answering import load_qa_chain

# 🧠 Load local LLM
llm = Ollama(model="phi3")

# 📄 Load PDF file
pdf_path = "data/sample.pdf"
loader = PyPDFLoader(pdf_path)
documents = loader.load()

# ✂️ Split text into chunks (VERY IMPORTANT for RAG)
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)

docs = text_splitter.split_documents(documents)

# 🧠 Create QA chain
chain = load_qa_chain(llm, chain_type="stuff")

print("\n📄 PDF Chatbot Started (type 'exit' to stop)\n")

while True:

    query = input("Ask Question: ")

    if query.lower() == "exit":
        break

    # 🤖 AI Answer from PDF
    response = chain.run(input_documents=docs, question=query)

    print("\nAI Answer:\n", response, "\n")
