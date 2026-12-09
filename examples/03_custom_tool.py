"""03 - Write your own tool with the @tool decorator.

The function's type hints become the tool's input schema and its docstring
becomes the description the LLM sees.

Run: python examples/03_custom_tool.py
"""

import asyncio

from beeai_framework.agents.requirement import RequirementAgent
from beeai_framework.agents.requirement.requirements.conditional import ConditionalRequirement
from beeai_framework.errors import FrameworkError
from beeai_framework.middleware.trajectory import GlobalTrajectoryMiddleware
from beeai_framework.tools import Tool, tool

from common import get_llm


@tool
def compound_interest(principal: float, annual_rate_pct: float, years: int) -> str:
    """Calculate the future value of an investment with annual compounding.

    Args:
        principal: Starting amount.
        annual_rate_pct: Annual interest rate in percent, e.g. 5 for 5%.
        years: Number of years.
    """
    value = principal * (1 + annual_rate_pct / 100) ** years
    return f"Future value after {years} years: {value:,.2f}"


async def main() -> None:
    agent = RequirementAgent(
        llm=get_llm(),
        tools=[compound_interest],
        # Make sure the model uses the calculator instead of guessing the math.
        requirements=[ConditionalRequirement(compound_interest, min_invocations=1)],
        role="Finance Tutor",
        instructions="Always use the compound_interest tool for calculations.",
        middlewares=[GlobalTrajectoryMiddleware(included=[Tool])],
    )

    question = "If I invest $10,000 at 6% per year, how much will I have in 15 years?"
    print(f"User: {question}\n")

    try:
        response = await agent.run(question)
        print("\nAgent:", response.last_message.text)
    except FrameworkError as err:
        print("Error:", err.explain())


if __name__ == "__main__":
    asyncio.run(main())
