import requests
import json

user_input = input("Ask Anything: ")

url = "http://localhost:11434/api/chat"

payload = {
    "model": "phi3",
    "messages": [{"role": "user", "content": user_input}],
    "stream": True,
}

try:
    response = requests.post(url, json=payload, stream=True)

    print("\nAI Response:\n")

    for line in response.iter_lines():

        if not line:
            continue

        try:
            data = json.loads(line.decode("utf-8"))

            if "message" in data and "content" in data["message"]:
                print(data["message"]["content"], end="", flush=True)

        except json.JSONDecodeError:
            continue

except requests.exceptions.ConnectionError:
    print("❌ Ollama is NOT running")

except Exception as e:
    print("❌ Unexpected error:", e)
