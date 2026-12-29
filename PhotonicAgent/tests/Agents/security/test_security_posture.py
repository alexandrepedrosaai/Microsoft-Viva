import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.security.security_posture import SecurityPostureAgent

@pytest.mark.asyncio
async def test_security_posture_metadata_contract():
    agent = SecurityPostureAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "security.security_posture"
    assert info["domain"] == "security"
    assert set(info["supported_intents"]) == set(['assess', 'summarize', 'report'])
    assert info["read_sources"] == ['security.alert.read', 'device.read.all']

@pytest.mark.asyncio
async def test_security_posture_rejects_unknown_intent():
    agent = SecurityPostureAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_security_posture_rejects_write_mode():
    agent = SecurityPostureAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
