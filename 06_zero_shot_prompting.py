import requests

#  User input
user_input = input("Enter sentence: ")

#  Few-shot prompt (with examples)
prompt = f"""
Classify sentiment of sentences.

Examples:

Sentence: I love this phone
Sentiment: Positive

Sentence: This service is terrible
Sentiment: Negative

Sentence: The meeting was okay
Sentiment: Neutral

Now classify:

Sentence: {user_input}
Sentiment:
"""

# Call local LLM
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "phi3", "prompt": prompt, "stream": False},
)

data = response.json()

print("\nAI Output:\n")
print(data["response"])
