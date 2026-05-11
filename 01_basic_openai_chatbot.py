from transformers import pipeline

# Load model (small & local)
chatbot = pipeline("text-generation", model="microsoft/DialoGPT-medium")

user_input = input("Ask Anything: ")

response = chatbot(user_input, max_length=100, do_sample=True)

print("\nAI Response:\n")
print(response[0]["generated_text"])
