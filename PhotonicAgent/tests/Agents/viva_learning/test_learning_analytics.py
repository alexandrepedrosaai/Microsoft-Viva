import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_learning.learning_analytics import LearningAnalyticsAgent

@pytest.mark.asyncio
async def test_learning_analytics_metadata_contract():
    agent = LearningAnalyticsAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_learning.learning_analytics"
    assert info["domain"] == "viva_learning"
    assert set(info["supported_intents"]) == set(['analyze', 'compare', 'report'])
    assert info["read_sources"] == ['learning.aggregate.read']

@pytest.mark.asyncio
async def test_learning_analytics_rejects_unknown_intent():
    agent = LearningAnalyticsAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_learning_analytics_rejects_write_mode():
    agent = LearningAnalyticsAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
