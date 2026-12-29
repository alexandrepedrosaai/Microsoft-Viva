import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_connections.connections_dashboard import DashboardCuratorAgent

@pytest.mark.asyncio
async def test_connections_dashboard_metadata_contract():
    agent = DashboardCuratorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_connections.connections_dashboard"
    assert info["domain"] == "viva_connections"
    assert set(info["supported_intents"]) == set(['curate', 'assess', 'validate'])
    assert info["read_sources"] == ['sharepoint.read', 'teams.app.read']

@pytest.mark.asyncio
async def test_connections_dashboard_rejects_unknown_intent():
    agent = DashboardCuratorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_connections_dashboard_rejects_write_mode():
    agent = DashboardCuratorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="curate",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
