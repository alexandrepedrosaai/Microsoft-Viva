import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_engage.leadership_listening import LeadershipListeningAgent

@pytest.mark.asyncio
async def test_leadership_listening_metadata_contract():
    agent = LeadershipListeningAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_engage.leadership_listening"
    assert info["domain"] == "viva_engage"
    assert set(info["supported_intents"]) == set(['assess', 'summarize', 'report'])
    assert info["read_sources"] == ['engage.community.read', 'engage.message.read']

@pytest.mark.asyncio
async def test_leadership_listening_rejects_unknown_intent():
    agent = LeadershipListeningAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_leadership_listening_rejects_write_mode():
    agent = LeadershipListeningAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
