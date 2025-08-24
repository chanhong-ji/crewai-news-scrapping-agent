import dotenv
from typing import List
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from crewai.agents.agent_builder.base_agent import BaseAgent


@CrewBase
class TranslatorCrew:
    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def translator(self) -> Agent:
        return Agent(
            config=self.agents_config["translator"],
            verbose=True,
        )

    @task
    def translate(self) -> Task:
        return Task(
            config=self.tasks_config["translate"],
            verbose=True,
            # agent=self.translator,
        )

    @task
    def retranslate(self) -> Task:
        return Task(
            config=self.tasks_config["retranslate"],
            verbose=True,
            # agent=self.translator,
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            verbose=True,
        )


TranslatorCrew().crew().kickoff(
    inputs={
        "text": "Hello, how are you?",
    }
)
