import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.endpoint_troubleshooting import EndpointTroubleshooterAgent

@pytest.mark.asyncio
async def test_endpoint_troubleshooting_metadata_contract():
    agent = EndpointTroubleshooterAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.endpoint_troubleshooting"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['diagnose', 'triage', 'summarize'])
    assert info["read_sources"] == ['device.read.all', 'diagnostics.read']

@pytest.mark.asyncio
async def test_endpoint_troubleshooting_rejects_unknown_intent():
    agent = EndpointTroubleshooterAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_endpoint_troubleshooting_rejects_write_mode():
    agent = EndpointTroubleshooterAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="diagnose",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
