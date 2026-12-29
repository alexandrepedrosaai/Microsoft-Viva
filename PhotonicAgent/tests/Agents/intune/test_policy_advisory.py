import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.policy_advisory import PolicyAdvisorAgent

@pytest.mark.asyncio
async def test_policy_advisory_metadata_contract():
    agent = PolicyAdvisorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.policy_advisory"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['assess', 'recommend', 'compare'])
    assert info["read_sources"] == ['device.read.all', 'policy.read']

@pytest.mark.asyncio
async def test_policy_advisory_rejects_unknown_intent():
    agent = PolicyAdvisorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_policy_advisory_rejects_write_mode():
    agent = PolicyAdvisorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
