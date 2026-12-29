import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_insights.change_impact import ChangeImpactAgent

@pytest.mark.asyncio
async def test_change_impact_metadata_contract():
    agent = ChangeImpactAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_insights.change_impact"
    assert info["domain"] == "viva_insights"
    assert set(info["supported_intents"]) == set(['analyze', 'compare', 'report'])
    assert info["read_sources"] == ['insights.aggregate.read', 'directory.org.read']

@pytest.mark.asyncio
async def test_change_impact_rejects_unknown_intent():
    agent = ChangeImpactAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_change_impact_rejects_write_mode():
    agent = ChangeImpactAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
