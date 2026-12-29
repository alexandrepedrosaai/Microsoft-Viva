import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.search.enterprise_search import EnterpriseSearchAgent

@pytest.mark.asyncio
async def test_enterprise_search_metadata_contract():
    agent = EnterpriseSearchAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "search.enterprise_search"
    assert info["domain"] == "search"
    assert set(info["supported_intents"]) == set(['search', 'summarize', 'recommend'])
    assert info["read_sources"] == ['search.read']

@pytest.mark.asyncio
async def test_enterprise_search_rejects_unknown_intent():
    agent = EnterpriseSearchAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_enterprise_search_rejects_write_mode():
    agent = EnterpriseSearchAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="search",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
