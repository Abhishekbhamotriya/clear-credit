from google.adk.agents import Agent

from clear_credit.config.model import AGENT_MODEL
from clear_credit.prompts.agent_prompts import LOAN_AGENT_PROMPT
from clear_credit.tools.loan_tools import check_application, list_applicants

decision_agent = Agent(
    name="decision_agent",
    model=AGENT_MODEL,
    description="Runs the policy check on an application and explains the result.",
    instruction=LOAN_AGENT_PROMPT,
    include_contents="none",
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
    tools=[list_applicants, check_application],
)