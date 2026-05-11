from langgraph.graph import StateGraph, END
from langchain_community.llms import Ollama
from typing import TypedDict

# 🤖 Load local LLM
llm = Ollama(model="phi3")

print("\n🤖 Multi-Agent System Started\n")

# =========================
# 🧠 STATE (Shared Memory)
# =========================


class AgentState(TypedDict):
    input: str
    plan: str
    draft: str
    final: str


# =========================
# 🧠 PLANNER AGENT
# =========================


def planner(state: AgentState):
    prompt = f"""
You are a planner AI.

Create a step-by-step plan for:

{state['input']}
"""
    plan = llm.invoke(prompt)
    return {"plan": plan}


# =========================
# 🛠 WORKER AGENT
# =========================


def worker(state: AgentState):
    prompt = f"""
You are an expert worker AI.

Follow this plan:
{state['plan']}

Now produce a detailed draft answer for:
{state['input']}
"""
    draft = llm.invoke(prompt)
    return {"draft": draft}


# =========================
# 🔍 REVIEWER AGENT
# =========================


def reviewer(state: AgentState):
    prompt = f"""
You are a reviewer AI.

Improve and finalize this answer:

{state['draft']}
"""
    final = llm.invoke(prompt)
    return {"final": final}


# =========================
# 🧠 BUILD GRAPH
# =========================

graph = StateGraph(AgentState)

graph.add_node("planner", planner)
graph.add_node("worker", worker)
graph.add_node("reviewer", reviewer)

graph.set_entry_point("planner")

graph.add_edge("planner", "worker")
graph.add_edge("worker", "reviewer")
graph.add_edge("reviewer", END)

app = graph.compile()

# =========================
# 🔁 RUN SYSTEM
# =========================

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    result = app.invoke({"input": user_input})

    print("\n🤖 FINAL ANSWER:\n")
    print(result["final"])
    print("\n" + "-" * 50)
