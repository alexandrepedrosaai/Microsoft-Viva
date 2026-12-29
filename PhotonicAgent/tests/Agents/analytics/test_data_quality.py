import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.analytics.data_quality import DataQualityAgent

@pytest.mark.asyncio
async def test_data_quality_metadata_contract():
    agent = DataQualityAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "analytics.data_quality"
    assert info["domain"] == "analytics"
    assert set(info["supported_intents"]) == set(['validate', 'assess', 'report'])
    assert info["read_sources"] == ['analytics.read']

@pytest.mark.asyncio
async def test_data_quality_rejects_unknown_intent():
    agent = DataQualityAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_data_quality_rejects_write_mode():
    agent = DataQualityAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="validate",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
