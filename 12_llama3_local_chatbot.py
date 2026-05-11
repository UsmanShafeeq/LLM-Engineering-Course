import requests

# User input
user_input = input("Ask Anything: ")

# Send request to Ollama
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "llama3", "prompt": user_input, "stream": False},
)

# Convert JSON response
data = response.json()

# Print AI response
print("\nAI Response:\n")
print(data["response"])
