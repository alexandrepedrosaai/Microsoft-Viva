import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.analytics.trend_analyzer import TrendAnalyzerAgent

@pytest.mark.asyncio
async def test_trend_analyzer_metadata_contract():
    agent = TrendAnalyzerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "analytics.trend_analyzer"
    assert info["domain"] == "analytics"
    assert set(info["supported_intents"]) == set(['analyze', 'compare', 'report'])
    assert info["read_sources"] == ['analytics.aggregate.read']

@pytest.mark.asyncio
async def test_trend_analyzer_rejects_unknown_intent():
    agent = TrendAnalyzerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_trend_analyzer_rejects_write_mode():
    agent = TrendAnalyzerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
