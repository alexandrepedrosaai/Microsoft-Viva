import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_connections.employee_communications import EmployeeCommsAgent

@pytest.mark.asyncio
async def test_employee_communications_metadata_contract():
    agent = EmployeeCommsAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_connections.employee_communications"
    assert info["domain"] == "viva_connections"
    assert set(info["supported_intents"]) == set(['draft', 'review', 'summarize'])
    assert info["read_sources"] == ['sharepoint.read', 'teams.read']

@pytest.mark.asyncio
async def test_employee_communications_rejects_unknown_intent():
    agent = EmployeeCommsAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_employee_communications_rejects_write_mode():
    agent = EmployeeCommsAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="draft",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
