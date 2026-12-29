import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_engage.knowledge_exchange import KnowledgeExchangeAgent

@pytest.mark.asyncio
async def test_knowledge_exchange_metadata_contract():
    agent = KnowledgeExchangeAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_engage.knowledge_exchange"
    assert info["domain"] == "viva_engage"
    assert set(info["supported_intents"]) == set(['discover', 'recommend', 'summarize'])
    assert info["read_sources"] == ['engage.community.read']

@pytest.mark.asyncio
async def test_knowledge_exchange_rejects_unknown_intent():
    agent = KnowledgeExchangeAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_knowledge_exchange_rejects_write_mode():
    agent = KnowledgeExchangeAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="discover",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
