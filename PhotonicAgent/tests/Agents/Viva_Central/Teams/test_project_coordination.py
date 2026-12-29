import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.teams.project_coordination import ProjectCoordinatorAgent

@pytest.mark.asyncio
async def test_project_coordination_metadata_contract():
    agent = ProjectCoordinatorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "teams.project_coordination"
    assert info["domain"] == "teams"
    assert set(info["supported_intents"]) == set(['assess', 'plan', 'report'])
    assert info["read_sources"] == ['teams.read', 'planner.read']

@pytest.mark.asyncio
async def test_project_coordination_rejects_unknown_intent():
    agent = ProjectCoordinatorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_project_coordination_rejects_write_mode():
    agent = ProjectCoordinatorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
