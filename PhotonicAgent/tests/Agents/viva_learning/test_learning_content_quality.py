import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_learning.learning_content_quality import ContentQualityAgent

@pytest.mark.asyncio
async def test_learning_content_quality_metadata_contract():
    agent = ContentQualityAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_learning.learning_content_quality"
    assert info["domain"] == "viva_learning"
    assert set(info["supported_intents"]) == set(['assess', 'classify', 'report'])
    assert info["read_sources"] == ['learning.catalog.read']

@pytest.mark.asyncio
async def test_learning_content_quality_rejects_unknown_intent():
    agent = ContentQualityAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_learning_content_quality_rejects_write_mode():
    agent = ContentQualityAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
