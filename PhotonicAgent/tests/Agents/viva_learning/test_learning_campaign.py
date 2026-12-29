import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_learning.learning_campaign import LearningCampaignAgent

@pytest.mark.asyncio
async def test_learning_campaign_metadata_contract():
    agent = LearningCampaignAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_learning.learning_campaign"
    assert info["domain"] == "viva_learning"
    assert set(info["supported_intents"]) == set(['plan', 'draft', 'assess'])
    assert info["read_sources"] == ['learning.catalog.read', 'teams.read']

@pytest.mark.asyncio
async def test_learning_campaign_rejects_unknown_intent():
    agent = LearningCampaignAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_learning_campaign_rejects_write_mode():
    agent = LearningCampaignAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="plan",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
