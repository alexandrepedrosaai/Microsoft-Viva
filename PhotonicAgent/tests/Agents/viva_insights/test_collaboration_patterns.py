import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_insights.collaboration_patterns import CollaborationPatternsAgent

@pytest.mark.asyncio
async def test_collaboration_patterns_metadata_contract():
    agent = CollaborationPatternsAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_insights.collaboration_patterns"
    assert info["domain"] == "viva_insights"
    assert set(info["supported_intents"]) == set(['analyze', 'summarize', 'compare'])
    assert info["read_sources"] == ['insights.aggregate.read']

@pytest.mark.asyncio
async def test_collaboration_patterns_rejects_unknown_intent():
    agent = CollaborationPatternsAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_collaboration_patterns_rejects_write_mode():
    agent = CollaborationPatternsAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
