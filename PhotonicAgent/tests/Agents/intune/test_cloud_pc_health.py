import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.cloud_pc_health import CloudPCHealthAgent

@pytest.mark.asyncio
async def test_cloud_pc_health_metadata_contract():
    agent = CloudPCHealthAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.cloud_pc_health"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['assess', 'diagnose', 'report'])
    assert info["read_sources"] == ['cloudpc.read', 'device.read.all']

@pytest.mark.asyncio
async def test_cloud_pc_health_rejects_unknown_intent():
    agent = CloudPCHealthAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_cloud_pc_health_rejects_write_mode():
    agent = CloudPCHealthAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
