import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.analytics.forecast_planner import ForecastPlannerAgent

@pytest.mark.asyncio
async def test_forecast_planner_metadata_contract():
    agent = ForecastPlannerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "analytics.forecast_planner"
    assert info["domain"] == "analytics"
    assert set(info["supported_intents"]) == set(['forecast', 'compare', 'report'])
    assert info["read_sources"] == ['analytics.aggregate.read']

@pytest.mark.asyncio
async def test_forecast_planner_rejects_unknown_intent():
    agent = ForecastPlannerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_forecast_planner_rejects_write_mode():
    agent = ForecastPlannerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="forecast",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
