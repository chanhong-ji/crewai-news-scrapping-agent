import dotenv
from typing import List
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from crewai.agents.agent_builder.base_agent import BaseAgent


@CrewBase
class NewsReaderAgent:
    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def news_hunter_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["news_hunter_agent"],
            verbose=True,
        )

    @agent
    def summarizer_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["summarizer_agent"],
            verbose=True,
        )

    @agent
    def curator_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["curator_agent"],
            verbose=True,
        )

    @task
    def content_harvesting_task(self) -> Task:
        return Task(
            config=self.tasks_config["content_harvesting_task"],
            verbose=True,
        )

    @task
    def summarization_task(self) -> Task:
        return Task(
            config=self.tasks_config["summarization_task"],
            verbose=True,
        )

    @task
    def final_report_assembly_task(self) -> Task:
        return Task(
            config=self.tasks_config["final_report_assembly_task"],
            verbose=True,
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            verbose=True,
        )


NewsReaderAgent().crew().kickoff()
