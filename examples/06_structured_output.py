"""06 - Get structured (typed) output from an agent.

Pass a Pydantic model as expected_output and read response.output_structured.

Run: python examples/06_structured_output.py
"""

import asyncio

from pydantic import BaseModel, Field

from beeai_framework.agents.requirement import RequirementAgent
from beeai_framework.errors import FrameworkError

from common import get_llm


class CourseIdea(BaseModel):
    title: str = Field(description="Short course title")
    level: str = Field(description="beginner, intermediate or advanced")
    topics: list[str] = Field(description="Three to five weekly topics")
    project: str = Field(description="A final project idea")


async def main() -> None:
    agent = RequirementAgent(
        llm=get_llm(),
        role="Curriculum Designer",
        instructions="Design practical university course outlines.",
    )

    try:
        response = await agent.run(
            "Propose a short course on building AI agents with Python for business students.",
            expected_output=CourseIdea,
        )
        idea = response.output_structured
        if idea is None:
            print("No structured output returned. Raw answer:\n", response.last_message.text)
            return
        print(idea.model_dump_json(indent=2) if hasattr(idea, "model_dump_json") else idea)
    except FrameworkError as err:
        print("Error:", err.explain())


if __name__ == "__main__":
    asyncio.run(main())
