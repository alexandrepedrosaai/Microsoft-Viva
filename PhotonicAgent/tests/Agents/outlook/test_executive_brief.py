import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.outlook.executive_brief import ExecutiveBriefAgent

@pytest.mark.asyncio
async def test_executive_brief_metadata_contract():
    agent = ExecutiveBriefAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "outlook.executive_brief"
    assert info["domain"] == "outlook"
    assert set(info["supported_intents"]) == set(['prepare', 'summarize', 'report'])
    assert info["read_sources"] == ['mail.read', 'calendar.read']

@pytest.mark.asyncio
async def test_executive_brief_rejects_unknown_intent():
    agent = ExecutiveBriefAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_executive_brief_rejects_write_mode():
    agent = ExecutiveBriefAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="prepare",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
