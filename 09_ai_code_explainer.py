import requests

# 🧠 System role (AI behavior control)
messages = [
    {
        "role": "system",
        "content": """
You are a senior software engineer and DevOps expert.

You help users with:
- Python coding
- Debugging errors
- Explaining code
- Writing optimized solutions

Always:
- Be clear
- Use simple English
- Give real-world examples
""",
    }
]

print("\n🤖 AI Coding Assistant Started (type 'exit' to stop)\n")

while True:

    # 👤 User input
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye 👋")
        break

    # 🧠 Add user message to memory
    messages.append({"role": "user", "content": user_input})

    # 🌐 Send request to local LLM (Ollama)
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={"model": "phi3", "messages": messages, "stream": False},
    )

    # 📦 Get response
    data = response.json()

    ai_reply = data["message"]["content"]

    # 🤖 Print AI response
    print("\nAI:\n", ai_reply, "\n")

    # 🧠 Store AI memory
    messages.append({"role": "assistant", "content": ai_reply})

    # 🔥 Keep memory small (performance boost)
    if len(messages) > 10:
        messages = messages[:1] + messages[-9:]
