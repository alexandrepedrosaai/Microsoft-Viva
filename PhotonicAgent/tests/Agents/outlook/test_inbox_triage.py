import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.outlook.inbox_triage import InboxTriageAgent

@pytest.mark.asyncio
async def test_inbox_triage_metadata_contract():
    agent = InboxTriageAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "outlook.inbox_triage"
    assert info["domain"] == "outlook"
    assert set(info["supported_intents"]) == set(['classify', 'summarize', 'extract_actions'])
    assert info["read_sources"] == ['mail.read']

@pytest.mark.asyncio
async def test_inbox_triage_rejects_unknown_intent():
    agent = InboxTriageAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_inbox_triage_rejects_write_mode():
    agent = InboxTriageAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="classify",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
