import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.outlook.calendar_optimizer import CalendarOptimizerAgent

@pytest.mark.asyncio
async def test_calendar_optimizer_metadata_contract():
    agent = CalendarOptimizerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "outlook.calendar_optimizer"
    assert info["domain"] == "outlook"
    assert set(info["supported_intents"]) == set(['analyze', 'recommend', 'compare'])
    assert info["read_sources"] == ['calendar.read']

@pytest.mark.asyncio
async def test_calendar_optimizer_rejects_unknown_intent():
    agent = CalendarOptimizerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_calendar_optimizer_rejects_write_mode():
    agent = CalendarOptimizerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
