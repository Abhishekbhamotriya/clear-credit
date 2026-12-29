from google.adk.agents import Agent

from clear_credit.callbacks.safety import mask_before_model
from clear_credit.config.model import AGENT_MODEL
from clear_credit.prompts.agent_prompts import DOCUMENT_AGENT_PROMPT
from clear_credit.tools.document_checker import check_documents
from clear_credit.tools.loan_tools import list_applicants

document_agent = Agent(
    name="document_agent",
    model=AGENT_MODEL,
    description="Finds missing documents and drafts the email asking for them.",
    instruction=DOCUMENT_AGENT_PROMPT,
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
    before_model_callback=mask_before_model,
    tools=[list_applicants, check_documents],
)