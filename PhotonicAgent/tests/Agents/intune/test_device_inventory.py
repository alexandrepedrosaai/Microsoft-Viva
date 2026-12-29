import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.device_inventory import DeviceInventoryAgent

@pytest.mark.asyncio
async def test_device_inventory_metadata_contract():
    agent = DeviceInventoryAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.device_inventory"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['inventory', 'assess', 'summarize'])
    assert info["read_sources"] == ['device.read.all']

@pytest.mark.asyncio
async def test_device_inventory_rejects_unknown_intent():
    agent = DeviceInventoryAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_device_inventory_rejects_write_mode():
    agent = DeviceInventoryAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="inventory",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
