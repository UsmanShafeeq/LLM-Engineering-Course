import requests
from langchain_community.llms import Ollama

# 🤖 Load local LLM
llm = Ollama(model="phi3")

print("\n🤖 AI Agent Started (type 'exit' to stop)\n")

# =========================
# 🧠 TOOLS (FUNCTIONS)
# =========================


def calculator_tool(expression):
    """Simple calculator tool"""
    try:
        return eval(expression)
    except:
        return "Invalid expression"


def weather_tool(city):
    """Fake weather tool (demo purpose)"""
    return f"Weather in {city}: 32°C, Sunny ☀"


def search_tool(query):
    """Fake search tool"""
    return f"Search results for '{query}': AI is transforming the world."


# =========================
# 🧠 AGENT LOGIC
# =========================


def agent(user_input):

    # 🧠 Ask LLM what to do
    prompt = f"""
You are an AI agent.

Decide which tool to use:
- calculator
- weather
- search
- none

User input:
{user_input}

Return only tool name and input.
"""

    decision = llm.invoke(prompt)

    decision = decision.lower()

    # 🔧 TOOL SELECTION
    if "calculator" in decision:
        return calculator_tool(user_input)

    elif "weather" in decision:
        return weather_tool(user_input)

    elif "search" in decision:
        return search_tool(user_input)

    else:
        return llm.invoke(user_input)


# =========================
# 🔁 CHAT LOOP
# =========================

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = agent(user_input)

    print("AI Agent:", response)
