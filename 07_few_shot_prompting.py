import requests

# User input
user_input = input("Enter sentence: ")

# Few-shot prompt
prompt = f"""
Classify the sentiment of the sentence.

Examples:

Sentence: I love this phone
Sentiment: Positive

Sentence: This service is terrible
Sentiment: Negative

Sentence: The meeting was okay
Sentiment: Neutral

Now classify this sentence:

Sentence: {user_input}
Sentiment:
"""

# Send request to Ollama
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "phi3", "prompt": prompt, "stream": False},
)

# Convert response
data = response.json()

# Print output
print("\nAI Response:\n")
print(data["response"])
