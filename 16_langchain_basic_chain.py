from langchain_core.prompts import PromptTemplate
from langchain_community.llms import Ollama

# 🧠 Load local model (phi3 / llama3)
llm = Ollama(model="phi3")

# 🧠 Create prompt template
template = PromptTemplate(
    input_variables=["topic"],
    template="""
You are an AI expert teacher.

Explain the topic in simple English with examples:

Topic: {topic}

Explanation:
""",
)

# 👤 User input
user_topic = input("Enter topic: ")

# 🧠 Format prompt
prompt = template.format(topic=user_topic)

# 🤖 Run LLM
response = llm.invoke(prompt)

# 📊 Output
print("\nAI Response:\n")
print(response)
