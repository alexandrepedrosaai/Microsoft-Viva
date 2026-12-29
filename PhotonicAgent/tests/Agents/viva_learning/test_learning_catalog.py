import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_learning.learning_catalog import LearningCatalogAgent

@pytest.mark.asyncio
async def test_learning_catalog_metadata_contract():
    agent = LearningCatalogAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_learning.learning_catalog"
    assert info["domain"] == "viva_learning"
    assert set(info["supported_intents"]) == set(['search', 'recommend', 'summarize'])
    assert info["read_sources"] == ['learning.catalog.read']

@pytest.mark.asyncio
async def test_learning_catalog_rejects_unknown_intent():
    agent = LearningCatalogAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_learning_catalog_rejects_write_mode():
    agent = LearningCatalogAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="search",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
