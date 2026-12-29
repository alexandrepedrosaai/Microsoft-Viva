import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.compliance_posture import CompliancePostureAgent

@pytest.mark.asyncio
async def test_compliance_posture_metadata_contract():
    agent = CompliancePostureAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.compliance_posture"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['assess', 'report', 'compare'])
    assert info["read_sources"] == ['device.read.all', 'compliance.read']

@pytest.mark.asyncio
async def test_compliance_posture_rejects_unknown_intent():
    agent = CompliancePostureAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_compliance_posture_rejects_write_mode():
    agent = CompliancePostureAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
