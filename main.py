import dotenv
from typing import List
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from crewai.agents.agent_builder.base_agent import BaseAgent
from tools import count_letters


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
        )

    @task
    def retranslate(self) -> Task:
        return Task(
            config=self.tasks_config["retranslate"],
            verbose=True,
        )

    @agent
    def counter(self) -> Agent:
        return Agent(
            config=self.agents_config["counter"],
            tools=[count_letters],
        )

    @task
    def count(self) -> Task:
        return Task(config=self.tasks_config["count"])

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
