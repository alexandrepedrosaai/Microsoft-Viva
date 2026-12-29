import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_insights.focus_time import FocusTimeAgent

@pytest.mark.asyncio
async def test_focus_time_metadata_contract():
    agent = FocusTimeAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_insights.focus_time"
    assert info["domain"] == "viva_insights"
    assert set(info["supported_intents"]) == set(['analyze', 'recommend', 'report'])
    assert info["read_sources"] == ['insights.aggregate.read']

@pytest.mark.asyncio
async def test_focus_time_rejects_unknown_intent():
    agent = FocusTimeAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_focus_time_rejects_write_mode():
    agent = FocusTimeAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
