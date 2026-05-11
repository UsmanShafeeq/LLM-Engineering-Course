from crewai import Agent, Task, Crew
from langchain_community.llms import Ollama

# 🤖 Local LLM
llm = Ollama(model="phi3")

print("\n🚀 CrewAI Research System Started\n")

# =========================
# 🧠 1. DEFINE AGENTS
# =========================

researcher = Agent(
    role="Researcher",
    goal="Collect detailed information about the topic",
    backstory="Expert researcher who finds accurate technical information.",
    llm=llm,
)

writer = Agent(
    role="Writer",
    goal="Convert research into clear and structured report",
    backstory="Professional technical writer.",
    llm=llm,
)

reviewer = Agent(
    role="Reviewer",
    goal="Improve and correct the final report",
    backstory="Senior AI reviewer ensuring quality output.",
    llm=llm,
)

# =========================
# 🧠 2. DEFINE TASKS
# =========================

topic = input("Enter research topic: ")

task1 = Task(description=f"Research deeply about: {topic}", agent=researcher)

task2 = Task(description="Write structured report from research", agent=writer)

task3 = Task(description="Review and improve final report", agent=reviewer)

# =========================
# 🧠 3. CREATE CREW
# =========================

crew = Crew(
    agents=[researcher, writer, reviewer], tasks=[task1, task2, task3], verbose=True
)

# =========================
# 🚀 RUN SYSTEM
# =========================

result = crew.kickoff()

print("\n📄 FINAL REPORT:\n")
print(result)
