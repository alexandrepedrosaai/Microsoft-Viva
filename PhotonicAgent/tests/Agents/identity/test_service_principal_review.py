import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.identity.service_principal_review import ServicePrincipalReviewAgent

@pytest.mark.asyncio
async def test_service_principal_review_metadata_contract():
    agent = ServicePrincipalReviewAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "identity.service_principal_review"
    assert info["domain"] == "identity"
    assert set(info["supported_intents"]) == set(['audit', 'assess', 'report'])
    assert info["read_sources"] == ['app.read', 'role.read']

@pytest.mark.asyncio
async def test_service_principal_review_rejects_unknown_intent():
    agent = ServicePrincipalReviewAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_service_principal_review_rejects_write_mode():
    agent = ServicePrincipalReviewAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="audit",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
