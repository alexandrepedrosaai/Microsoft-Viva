import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.identity.group_governance import GroupGovernanceAgent

@pytest.mark.asyncio
async def test_group_governance_metadata_contract():
    agent = GroupGovernanceAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "identity.group_governance"
    assert info["domain"] == "identity"
    assert set(info["supported_intents"]) == set(['audit', 'assess', 'recommend'])
    assert info["read_sources"] == ['group.read']

@pytest.mark.asyncio
async def test_group_governance_rejects_unknown_intent():
    agent = GroupGovernanceAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_group_governance_rejects_write_mode():
    agent = GroupGovernanceAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="audit",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
