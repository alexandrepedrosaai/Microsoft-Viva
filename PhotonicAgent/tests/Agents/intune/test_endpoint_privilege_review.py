import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.endpoint_privilege_review import PrivilegedEndpointAgent

@pytest.mark.asyncio
async def test_endpoint_privilege_review_metadata_contract():
    agent = PrivilegedEndpointAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.endpoint_privilege_review"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['assess', 'triage', 'report'])
    assert info["read_sources"] == ['epm.read', 'device.read.all']

@pytest.mark.asyncio
async def test_endpoint_privilege_review_rejects_unknown_intent():
    agent = PrivilegedEndpointAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_endpoint_privilege_review_rejects_write_mode():
    agent = PrivilegedEndpointAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
