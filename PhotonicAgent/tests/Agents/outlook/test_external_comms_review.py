import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.outlook.external_comms_review import ExternalCommsReviewAgent

@pytest.mark.asyncio
async def test_external_comms_review_metadata_contract():
    agent = ExternalCommsReviewAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "outlook.external_comms_review"
    assert info["domain"] == "outlook"
    assert set(info["supported_intents"]) == set(['review', 'classify', 'draft'])
    assert info["read_sources"] == ['mail.read']

@pytest.mark.asyncio
async def test_external_comms_review_rejects_unknown_intent():
    agent = ExternalCommsReviewAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_external_comms_review_rejects_write_mode():
    agent = ExternalCommsReviewAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="review",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
