import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.teams.teams_knowledge import TeamsKnowledgeAgent

@pytest.mark.asyncio
async def test_teams_knowledge_metadata_contract():
    agent = TeamsKnowledgeAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "teams.teams_knowledge"
    assert info["domain"] == "teams"
    assert set(info["supported_intents"]) == set(['search', 'summarize', 'recommend'])
    assert info["read_sources"] == ['teams.read', 'sharepoint.read']

@pytest.mark.asyncio
async def test_teams_knowledge_rejects_unknown_intent():
    agent = TeamsKnowledgeAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_teams_knowledge_rejects_write_mode():
    agent = TeamsKnowledgeAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="search",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
