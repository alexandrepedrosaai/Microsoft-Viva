import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_engage.community_governance import CommunityGovernanceAgent

@pytest.mark.asyncio
async def test_community_governance_metadata_contract():
    agent = CommunityGovernanceAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_engage.community_governance"
    assert info["domain"] == "viva_engage"
    assert set(info["supported_intents"]) == set(['audit', 'assess', 'recommend'])
    assert info["read_sources"] == ['engage.community.read']

@pytest.mark.asyncio
async def test_community_governance_rejects_unknown_intent():
    agent = CommunityGovernanceAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_community_governance_rejects_write_mode():
    agent = CommunityGovernanceAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="audit",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
