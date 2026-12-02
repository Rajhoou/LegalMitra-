from crewai import Task
from Agents.legal_precedent_agent import legal_precedent_agent
from Task.case_intake_task import case_intake_task
from Task.ipc_section_task import ipc_section_task

legal_precedent_task = Task(
    agent=legal_precedent_agent,
    context=[case_intake_task, ipc_section_task],
    description=(
        "Using the case summary and IPC sections from the previous tasks, "
        "identify up to 3 relevant Indian legal precedents. "
        "Do NOT invent case names or citations. If you are not sure a case exists, "
        "say 'no verified precedent found'. Keep the answer under 250 words."
    ),
    expected_output=(
        "A short list of precedents with case name, court, year and a one-line "
        "relevance note, or a statement that no verified precedent was found."
    ),
)
