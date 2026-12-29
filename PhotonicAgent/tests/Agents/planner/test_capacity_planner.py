import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.planner.capacity_planner import CapacityPlannerAgent

@pytest.mark.asyncio
async def test_capacity_planner_metadata_contract():
    agent = CapacityPlannerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "planner.capacity_planner"
    assert info["domain"] == "planner"
    assert set(info["supported_intents"]) == set(['analyze', 'recommend', 'report'])
    assert info["read_sources"] == ['planner.aggregate.read']

@pytest.mark.asyncio
async def test_capacity_planner_rejects_unknown_intent():
    agent = CapacityPlannerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_capacity_planner_rejects_write_mode():
    agent = CapacityPlannerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
