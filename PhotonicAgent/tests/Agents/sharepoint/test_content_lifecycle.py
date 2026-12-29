import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.sharepoint.content_lifecycle import ContentLifecycleAgent

@pytest.mark.asyncio
async def test_content_lifecycle_metadata_contract():
    agent = ContentLifecycleAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "sharepoint.content_lifecycle"
    assert info["domain"] == "sharepoint"
    assert set(info["supported_intents"]) == set(['assess', 'plan', 'report'])
    assert info["read_sources"] == ['sites.read', 'files.read']

@pytest.mark.asyncio
async def test_content_lifecycle_rejects_unknown_intent():
    agent = ContentLifecycleAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_content_lifecycle_rejects_write_mode():
    agent = ContentLifecycleAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
