import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_connections.intranet_navigation import IntranetNavigatorAgent

@pytest.mark.asyncio
async def test_intranet_navigation_metadata_contract():
    agent = IntranetNavigatorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_connections.intranet_navigation"
    assert info["domain"] == "viva_connections"
    assert set(info["supported_intents"]) == set(['search', 'summarize', 'recommend'])
    assert info["read_sources"] == ['sharepoint.read']

@pytest.mark.asyncio
async def test_intranet_navigation_rejects_unknown_intent():
    agent = IntranetNavigatorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_intranet_navigation_rejects_write_mode():
    agent = IntranetNavigatorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="search",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
