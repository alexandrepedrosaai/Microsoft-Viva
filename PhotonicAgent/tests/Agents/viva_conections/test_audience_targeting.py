import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_connections.audience_targeting import AudienceTargetingAgent

@pytest.mark.asyncio
async def test_audience_targeting_metadata_contract():
    agent = AudienceTargetingAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_connections.audience_targeting"
    assert info["domain"] == "viva_connections"
    assert set(info["supported_intents"]) == set(['assess', 'validate', 'recommend'])
    assert info["read_sources"] == ['directory.read', 'sharepoint.read']

@pytest.mark.asyncio
async def test_audience_targeting_rejects_unknown_intent():
    agent = AudienceTargetingAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_audience_targeting_rejects_write_mode():
    agent = AudienceTargetingAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
