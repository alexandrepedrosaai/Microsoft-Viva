import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.teams.channel_moderation import ChannelModeratorAgent

@pytest.mark.asyncio
async def test_channel_moderation_metadata_contract():
    agent = ChannelModeratorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "teams.channel_moderation"
    assert info["domain"] == "teams"
    assert set(info["supported_intents"]) == set(['assess', 'classify', 'recommend'])
    assert info["read_sources"] == ['teams.channel.read']

@pytest.mark.asyncio
async def test_channel_moderation_rejects_unknown_intent():
    agent = ChannelModeratorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_channel_moderation_rejects_write_mode():
    agent = ChannelModeratorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
