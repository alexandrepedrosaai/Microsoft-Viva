import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.workflow.sla_monitor import SlaMonitorAgent

@pytest.mark.asyncio
async def test_sla_monitor_metadata_contract():
    agent = SlaMonitorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "workflow.sla_monitor"
    assert info["domain"] == "workflow"
    assert set(info["supported_intents"]) == set(['monitor', 'report', 'recommend'])
    assert info["read_sources"] == ['workflow.read']

@pytest.mark.asyncio
async def test_sla_monitor_rejects_unknown_intent():
    agent = SlaMonitorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_sla_monitor_rejects_write_mode():
    agent = SlaMonitorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="monitor",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
