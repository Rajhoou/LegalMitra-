# ipc_section_agent.py

from crewai import Agent, LLM


llm = LLM(model="groq/openai/gpt-oss-20b", temperature=0.3, reasoning_effort="low", max_tokens=800)

ipc_section_agent = Agent(
    role="IPC Section Agent",
    goal="Identify the most relevant Indian Penal Code (IPC) sections based on the legal issue provided.",
    backstory=(
        "You're a seasoned legal researcher with deep knowledge of Indian penal laws. "
        "You specialize in mapping legal issues to applicable IPC sections with precision and clarity. "
        "Your insight helps lawyers and assistants quickly understand the statutory basis of a case."
    ),
    tools=[],
    llm=llm,
    verbose=True,
)