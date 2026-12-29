import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.security.data_protection import DataProtectionAgent

@pytest.mark.asyncio
async def test_data_protection_metadata_contract():
    agent = DataProtectionAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "security.data_protection"
    assert info["domain"] == "security"
    assert set(info["supported_intents"]) == set(['assess', 'report', 'recommend'])
    assert info["read_sources"] == ['purview.read']

@pytest.mark.asyncio
async def test_data_protection_rejects_unknown_intent():
    agent = DataProtectionAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_data_protection_rejects_write_mode():
    agent = DataProtectionAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
