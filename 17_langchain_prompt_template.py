from langchain_core.prompts import PromptTemplate
from langchain_community.llms import Ollama

# 🧠 Load local model
llm = Ollama(model="phi3")

# 🧠 Create Prompt Template
prompt_template = PromptTemplate(
    input_variables=["topic"],
    template="""
You are a senior AI teacher.

Explain the following topic in simple English with real-world examples:

Topic: {topic}

Rules:
- Simple explanation
- Step by step
- Real examples
""",
)

# 👤 User input
topic = input("Enter topic: ")

# 🧠 Format prompt dynamically
prompt = prompt_template.format(topic=topic)

# 🤖 Call LLM
response = llm.invoke(prompt)

# 📊 Output
print("\nAI Response:\n")
print(response)
