import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_engage.community_health import CommunityHealthAgent

@pytest.mark.asyncio
async def test_community_health_metadata_contract():
    agent = CommunityHealthAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_engage.community_health"
    assert info["domain"] == "viva_engage"
    assert set(info["supported_intents"]) == set(['assess', 'report', 'summarize'])
    assert info["read_sources"] == ['engage.community.read']

@pytest.mark.asyncio
async def test_community_health_rejects_unknown_intent():
    agent = CommunityHealthAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_community_health_rejects_write_mode():
    agent = CommunityHealthAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
