import requests

# User input
user_input = input("Ask Question: ")

# Chain of Thought prompt
prompt = f"""
You are a senior AI reasoning assistant.

Solve the following problem step by step.

Question:
{user_input}

Rules:
- Explain each step clearly
- Think carefully before answering
- Give final answer at the end
"""

# Send request to Ollama
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "phi3", "prompt": prompt, "stream": False},
)

# Convert response
data = response.json()

# Print output
print("\nAI Reasoning:\n")
print(data["response"])
