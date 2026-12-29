import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.sharepoint.access_review import AccessReviewAgent

@pytest.mark.asyncio
async def test_access_review_metadata_contract():
    agent = AccessReviewAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "sharepoint.access_review"
    assert info["domain"] == "sharepoint"
    assert set(info["supported_intents"]) == set(['audit', 'assess', 'recommend'])
    assert info["read_sources"] == ['sites.read', 'permissions.read']

@pytest.mark.asyncio
async def test_access_review_rejects_unknown_intent():
    agent = AccessReviewAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_access_review_rejects_write_mode():
    agent = AccessReviewAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="audit",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
