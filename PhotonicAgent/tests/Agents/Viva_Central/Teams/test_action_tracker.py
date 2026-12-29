import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.teams.action_tracker import ActionTrackerAgent

@pytest.mark.asyncio
async def test_action_tracker_metadata_contract():
    agent = ActionTrackerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "teams.action_tracker"
    assert info["domain"] == "teams"
    assert set(info["supported_intents"]) == set(['extract_actions', 'track', 'report'])
    assert info["read_sources"] == ['teams.read', 'planner.read']

@pytest.mark.asyncio
async def test_action_tracker_rejects_unknown_intent():
    agent = ActionTrackerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_action_tracker_rejects_write_mode():
    agent = ActionTrackerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="extract_actions",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
