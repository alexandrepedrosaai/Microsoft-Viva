import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.security.incident_triage import IncidentTriageAgent

@pytest.mark.asyncio
async def test_incident_triage_metadata_contract():
    agent = IncidentTriageAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "security.incident_triage"
    assert info["domain"] == "security"
    assert set(info["supported_intents"]) == set(['triage', 'classify', 'summarize'])
    assert info["read_sources"] == ['security.incident.read']

@pytest.mark.asyncio
async def test_incident_triage_rejects_unknown_intent():
    agent = IncidentTriageAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_incident_triage_rejects_write_mode():
    agent = IncidentTriageAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="triage",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
