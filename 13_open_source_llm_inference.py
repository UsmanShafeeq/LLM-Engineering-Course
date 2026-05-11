import requests

# 🧠 Chat memory (important for context)
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. Reply in simple English."
    }
]

print("\n🤖 LLaMA3 Local Chatbot Started (type 'exit' to stop)\n")

while True:

    # 👤 User input
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chat ended 👋")
        break

    # 🧠 Add user message to memory
    messages.append({"role": "user", "content": user_input})

    # 🌐 Call Ollama API
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "llama3",
            "messages": messages,
            "stream": False
        }
    )

    # 📦 Get response
    data = response.json()

    ai_reply = data["message"]["content"]

    # 🤖 Print AI response
    print("\nAI:", ai_reply, "\n")

    # 🧠 Save AI response in memory
    messages.append({"role": "assistant", "content": ai_reply})

    # ⚡ Memory optimization (avoid slow performance)
    if len(messages) > 10:
        messages = messages[:1] + messages[-9:]