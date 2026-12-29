import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.security.threat_hunting_brief import ThreatHuntingBriefAgent

@pytest.mark.asyncio
async def test_threat_hunting_brief_metadata_contract():
    agent = ThreatHuntingBriefAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "security.threat_hunting_brief"
    assert info["domain"] == "security"
    assert set(info["supported_intents"]) == set(['summarize', 'plan', 'report'])
    assert info["read_sources"] == ['security.hunting.read']

@pytest.mark.asyncio
async def test_threat_hunting_brief_rejects_unknown_intent():
    agent = ThreatHuntingBriefAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_threat_hunting_brief_rejects_write_mode():
    agent = ThreatHuntingBriefAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="summarize",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
