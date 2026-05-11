import requests
import json

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. Reply in simple English.",
    }
]

print("AI assistant started (type 'exit' to stop)")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    # Keep memory small (performance optimization)
    if len(messages) > 6:
        messages = messages[-6:]

    response = requests.post(
        "http://localhost:11434/api/chat",
        json={"model": "phi3", "messages": messages, "stream": True},
        stream=True,
    )

    print("AI: ", end="", flush=True)

    full_reply = ""

    for line in response.iter_lines():
        if line:
            try:
                data = json.loads(line.decode("utf-8"))

                if "message" in data and "content" in data["message"]:
                    chunk = data["message"]["content"]
                    full_reply += chunk
                    print(chunk, end="", flush=True)

            except json.JSONDecodeError:
                continue

    print()

    # Save assistant response to memory
    messages.append({"role": "assistant", "content": full_reply})
