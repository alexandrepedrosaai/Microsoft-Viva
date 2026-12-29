import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.planner.task_decomposer import TaskDecomposerAgent

@pytest.mark.asyncio
async def test_task_decomposer_metadata_contract():
    agent = TaskDecomposerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "planner.task_decomposer"
    assert info["domain"] == "planner"
    assert set(info["supported_intents"]) == set(['decompose', 'plan', 'validate'])
    assert info["read_sources"] == ['planner.read']

@pytest.mark.asyncio
async def test_task_decomposer_rejects_unknown_intent():
    agent = TaskDecomposerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_task_decomposer_rejects_write_mode():
    agent = TaskDecomposerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="decompose",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
