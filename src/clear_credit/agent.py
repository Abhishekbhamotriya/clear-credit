from google.adk.agents import Agent

from clear_credit.config import settings
from clear_credit.prompts.agent_prompts import LOAN_AGENT_PROMPT
from clear_credit.tools.loan_tools import check_application, list_applicants

root_agent = Agent(
    name="loan_agent",
    model=settings.GEMINI_MODEL,
    instruction=LOAN_AGENT_PROMPT,
    tools=[list_applicants, check_application],
)