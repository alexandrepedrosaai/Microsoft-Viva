import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.autopilot_readiness import AutopilotReadinessAgent

@pytest.mark.asyncio
async def test_autopilot_readiness_metadata_contract():
    agent = AutopilotReadinessAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.autopilot_readiness"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['assess', 'validate', 'report'])
    assert info["read_sources"] == ['device.read.all', 'autopilot.read']

@pytest.mark.asyncio
async def test_autopilot_readiness_rejects_unknown_intent():
    agent = AutopilotReadinessAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_autopilot_readiness_rejects_write_mode():
    agent = AutopilotReadinessAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
