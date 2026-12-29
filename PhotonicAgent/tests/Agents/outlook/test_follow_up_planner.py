import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.outlook.follow_up_planner import FollowUpPlannerAgent

@pytest.mark.asyncio
async def test_follow_up_planner_metadata_contract():
    agent = FollowUpPlannerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "outlook.follow_up_planner"
    assert info["domain"] == "outlook"
    assert set(info["supported_intents"]) == set(['extract_actions', 'draft', 'plan'])
    assert info["read_sources"] == ['mail.read', 'planner.read']

@pytest.mark.asyncio
async def test_follow_up_planner_rejects_unknown_intent():
    agent = FollowUpPlannerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_follow_up_planner_rejects_write_mode():
    agent = FollowUpPlannerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="extract_actions",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
