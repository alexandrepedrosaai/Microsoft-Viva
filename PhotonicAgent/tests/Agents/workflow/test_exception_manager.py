import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.workflow.exception_manager import ExceptionManagerAgent

@pytest.mark.asyncio
async def test_exception_manager_metadata_contract():
    agent = ExceptionManagerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "workflow.exception_manager"
    assert info["domain"] == "workflow"
    assert set(info["supported_intents"]) == set(['classify', 'route', 'report'])
    assert info["read_sources"] == ['workflow.read']

@pytest.mark.asyncio
async def test_exception_manager_rejects_unknown_intent():
    agent = ExceptionManagerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_exception_manager_rejects_write_mode():
    agent = ExceptionManagerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="classify",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
