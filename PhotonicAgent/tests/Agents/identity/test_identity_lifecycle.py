import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.identity.identity_lifecycle import LifecycleReviewerAgent

@pytest.mark.asyncio
async def test_identity_lifecycle_metadata_contract():
    agent = LifecycleReviewerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "identity.identity_lifecycle"
    assert info["domain"] == "identity"
    assert set(info["supported_intents"]) == set(['assess', 'report', 'recommend'])
    assert info["read_sources"] == ['directory.read']

@pytest.mark.asyncio
async def test_identity_lifecycle_rejects_unknown_intent():
    agent = LifecycleReviewerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_identity_lifecycle_rejects_write_mode():
    agent = LifecycleReviewerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
