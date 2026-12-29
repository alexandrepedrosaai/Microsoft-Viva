import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.identity.guest_access_review import GuestAccessReviewAgent

@pytest.mark.asyncio
async def test_guest_access_review_metadata_contract():
    agent = GuestAccessReviewAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "identity.guest_access_review"
    assert info["domain"] == "identity"
    assert set(info["supported_intents"]) == set(['audit', 'assess', 'recommend'])
    assert info["read_sources"] == ['directory.guest.read']

@pytest.mark.asyncio
async def test_guest_access_review_rejects_unknown_intent():
    agent = GuestAccessReviewAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_guest_access_review_rejects_write_mode():
    agent = GuestAccessReviewAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="audit",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
