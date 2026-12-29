import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.search.knowledge_gap import KnowledgeGapAgent

@pytest.mark.asyncio
async def test_knowledge_gap_metadata_contract():
    agent = KnowledgeGapAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "search.knowledge_gap"
    assert info["domain"] == "search"
    assert set(info["supported_intents"]) == set(['assess', 'report', 'recommend'])
    assert info["read_sources"] == ['search.read']

@pytest.mark.asyncio
async def test_knowledge_gap_rejects_unknown_intent():
    agent = KnowledgeGapAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_knowledge_gap_rejects_write_mode():
    agent = KnowledgeGapAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
