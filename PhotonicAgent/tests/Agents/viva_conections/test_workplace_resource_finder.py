import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_connections.workplace_resource_finder import ResourceFinderAgent

@pytest.mark.asyncio
async def test_workplace_resource_finder_metadata_contract():
    agent = ResourceFinderAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_connections.workplace_resource_finder"
    assert info["domain"] == "viva_connections"
    assert set(info["supported_intents"]) == set(['search', 'recommend', 'summarize'])
    assert info["read_sources"] == ['sharepoint.read']

@pytest.mark.asyncio
async def test_workplace_resource_finder_rejects_unknown_intent():
    agent = ResourceFinderAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_workplace_resource_finder_rejects_write_mode():
    agent = ResourceFinderAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="search",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
