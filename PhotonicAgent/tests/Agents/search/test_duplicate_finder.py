import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.search.duplicate_finder import DuplicateFinderAgent

@pytest.mark.asyncio
async def test_duplicate_finder_metadata_contract():
    agent = DuplicateFinderAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "search.duplicate_finder"
    assert info["domain"] == "search"
    assert set(info["supported_intents"]) == set(['detect', 'compare', 'report'])
    assert info["read_sources"] == ['sites.read', 'files.read']

@pytest.mark.asyncio
async def test_duplicate_finder_rejects_unknown_intent():
    agent = DuplicateFinderAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_duplicate_finder_rejects_write_mode():
    agent = DuplicateFinderAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="detect",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
