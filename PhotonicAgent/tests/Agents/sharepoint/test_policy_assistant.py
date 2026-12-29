import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.sharepoint.policy_assistant import PolicyAssistantAgent

@pytest.mark.asyncio
async def test_policy_assistant_metadata_contract():
    agent = PolicyAssistantAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "sharepoint.policy_assistant"
    assert info["domain"] == "sharepoint"
    assert set(info["supported_intents"]) == set(['search', 'summarize', 'explain'])
    assert info["read_sources"] == ['sites.read', 'files.read']

@pytest.mark.asyncio
async def test_policy_assistant_rejects_unknown_intent():
    agent = PolicyAssistantAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_policy_assistant_rejects_write_mode():
    agent = PolicyAssistantAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="search",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
