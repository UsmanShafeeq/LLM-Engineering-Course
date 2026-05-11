import requests


# 🧠 Function to generate structured prompt
def build_prompt(user_input, task_type="general"):

    if task_type == "coding":
        prompt = f"""
You are a senior Python developer.

Task: Write clean, optimized Python code.

User Request:
{user_input}

Rules:
- No explanation
- Only code
"""

    elif task_type == "email":
        prompt = f"""
You are an email writing assistant.

Write a professional email for:

{user_input}

Rules:
- Formal tone
- Short and clear
"""

    else:
        prompt = f"""
You are a helpful AI assistant.

Answer the following:

{user_input}
"""

    return prompt


# 🧠 User input
user_input = input("Enter your query: ")

# 🧠 Select task type
task_type = input("Task type (general/coding/email): ")

# 🧠 Build prompt dynamically
final_prompt = build_prompt(user_input, task_type)

# 🌐 Send to local LLM (Ollama)
response = requests.post(
    "http://localhost:11434/api/generate",
    json={"model": "phi3", "prompt": final_prompt, "stream": False},
)

# 📦 Get response
data = response.json()

# 🧾 Print result
print("\nAI Response:\n")
print(data["response"])
