import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.identity.access_advisor import AccessAdvisorAgent

@pytest.mark.asyncio
async def test_access_advisor_metadata_contract():
    agent = AccessAdvisorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "identity.access_advisor"
    assert info["domain"] == "identity"
    assert set(info["supported_intents"]) == set(['assess', 'recommend', 'report'])
    assert info["read_sources"] == ['directory.read', 'role.read']

@pytest.mark.asyncio
async def test_access_advisor_rejects_unknown_intent():
    agent = AccessAdvisorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_access_advisor_rejects_write_mode():
    agent = AccessAdvisorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
