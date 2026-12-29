import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.update_ring_management import UpdateRingsAgent

@pytest.mark.asyncio
async def test_update_ring_management_metadata_contract():
    agent = UpdateRingsAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.update_ring_management"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['assess', 'compare', 'plan'])
    assert info["read_sources"] == ['device.read.all', 'update.read']

@pytest.mark.asyncio
async def test_update_ring_management_rejects_unknown_intent():
    agent = UpdateRingsAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_update_ring_management_rejects_write_mode():
    agent = UpdateRingsAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
