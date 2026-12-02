from crewai import Crew, Process

from Agents.case_intake_agents import case_intake_agent
from Agents.ipc_sections_agents import ipc_section_agent
from Agents.legal_precedent_agent import legal_precedent_agent
from Agents.legal_drafter_agent import legal_drafter_agent

from Task.case_intake_task import case_intake_task
from Task.ipc_section_task import ipc_section_task
from Task.legal_precedent_task import legal_precedent_task
from Task.legal_drafter_task import legal_drafter_task

legal_assistant_crew = Crew(
    agents=[case_intake_agent, ipc_section_agent,
            legal_precedent_agent, legal_drafter_agent],
    tasks=[case_intake_task, ipc_section_task,
           legal_precedent_task, legal_drafter_task],
    process=Process.sequential,
    max_rpm=6,
    verbose=True,
)