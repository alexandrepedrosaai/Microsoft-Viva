import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.workflow.approval_router import ApprovalRouterAgent

@pytest.mark.asyncio
async def test_approval_router_metadata_contract():
    agent = ApprovalRouterAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "workflow.approval_router"
    assert info["domain"] == "workflow"
    assert set(info["supported_intents"]) == set(['route', 'validate', 'report'])
    assert info["read_sources"] == ['workflow.read']

@pytest.mark.asyncio
async def test_approval_router_rejects_unknown_intent():
    agent = ApprovalRouterAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_approval_router_rejects_write_mode():
    agent = ApprovalRouterAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="route",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
