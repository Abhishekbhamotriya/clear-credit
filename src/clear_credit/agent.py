from google.adk.agents import Agent

from clear_credit.callbacks.safety import mask_before_model
from clear_credit.config.model import AGENT_MODEL
from clear_credit.prompts.agent_prompts import COORDINATOR_PROMPT
from clear_credit.sub_agents.decision_agent import decision_agent
from clear_credit.sub_agents.document_agent import document_agent
from clear_credit.tools.loan_tools import list_applicants

root_agent = Agent(
    name="loan_coordinator",
    model=AGENT_MODEL,
    instruction=COORDINATOR_PROMPT,
    # No chat history, so an old decision can never be repeated.
    include_contents="none",
    before_model_callback=mask_before_model,
    tools=[list_applicants],
    sub_agents=[document_agent, decision_agent],
)