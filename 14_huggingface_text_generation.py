from transformers import pipeline

# 🧠 Load text generation pipeline
generator = pipeline("text-generation", model="gpt2")

print("\n🤖 HuggingFace Text Generator Started (type 'exit' to stop)\n")

while True:

    # 👤 User input
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    # 🧠 Generate text
    result = generator(user_input, max_length=100, num_return_sequences=1)

    # 🤖 Output
    print("\nAI:\n")
    print(result[0]["generated_text"])
    print("\n" + "-" * 50 + "\n")
