import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.loader import build_registry

@pytest.mark.asyncio
async def test_agent_returns_read_only_result():
    agent = build_registry().get("intune.device_inventory")
    request = AgentRequest(actor_id="test-operator", intent="inventory")
    result = await agent.run(request)
    assert result.status == TaskStatus.COMPLETED
    assert result.proposals == []

@pytest.mark.asyncio
async def test_write_request_is_rejected_by_domain_agent():
    agent = build_registry().get("viva_insights.collaboration_patterns")
    request = AgentRequest(actor_id="test-operator", intent="analyze",
                           requested_mode=ActionMode.WRITE)
    result = await agent.run(request)
    assert result.status == TaskStatus.REJECTED
