import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.sharepoint.knowledge_indexing import KnowledgeIndexerAgent

@pytest.mark.asyncio
async def test_knowledge_indexing_metadata_contract():
    agent = KnowledgeIndexerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "sharepoint.knowledge_indexing"
    assert info["domain"] == "sharepoint"
    assert set(info["supported_intents"]) == set(['index', 'search', 'summarize'])
    assert info["read_sources"] == ['sites.read', 'files.read']

@pytest.mark.asyncio
async def test_knowledge_indexing_rejects_unknown_intent():
    agent = KnowledgeIndexerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_knowledge_indexing_rejects_write_mode():
    agent = KnowledgeIndexerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="index",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
