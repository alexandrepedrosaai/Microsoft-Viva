import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.planner.status_narrator import StatusNarratorAgent

@pytest.mark.asyncio
async def test_status_narrator_metadata_contract():
    agent = StatusNarratorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "planner.status_narrator"
    assert info["domain"] == "planner"
    assert set(info["supported_intents"]) == set(['summarize', 'report', 'draft'])
    assert info["read_sources"] == ['planner.read']

@pytest.mark.asyncio
async def test_status_narrator_rejects_unknown_intent():
    agent = StatusNarratorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_status_narrator_rejects_write_mode():
    agent = StatusNarratorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="summarize",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
