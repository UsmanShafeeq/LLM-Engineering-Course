from langchain_community.chat_models import ChatOllama
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

# 🧠 Load local LLM (Ollama)
llm = ChatOllama(model="phi3")

# 🧠 Memory system (stores chat history)
memory = ConversationBufferMemory()

# 🧠 Create conversation chain
chat = ConversationChain(llm=llm, memory=memory, verbose=False)

print("\n🤖 LangChain Memory Chatbot Started (type 'exit' to stop)\n")

while True:

    # 👤 User input
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chat ended 👋")
        break

    # 🤖 Get AI response
    response = chat.predict(input=user_input)

    # 📊 Print response
    print("\nAI:", response, "\n")
