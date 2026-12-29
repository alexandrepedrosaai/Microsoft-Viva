import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_engage.conversation_digest import ConversationDigestAgent

@pytest.mark.asyncio
async def test_conversation_digest_metadata_contract():
    agent = ConversationDigestAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_engage.conversation_digest"
    assert info["domain"] == "viva_engage"
    assert set(info["supported_intents"]) == set(['summarize', 'classify', 'extract_actions'])
    assert info["read_sources"] == ['engage.message.read']

@pytest.mark.asyncio
async def test_conversation_digest_rejects_unknown_intent():
    agent = ConversationDigestAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_conversation_digest_rejects_write_mode():
    agent = ConversationDigestAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="summarize",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
