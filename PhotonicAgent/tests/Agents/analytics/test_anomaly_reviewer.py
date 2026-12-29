import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.analytics.anomaly_reviewer import AnomalyReviewerAgent

@pytest.mark.asyncio
async def test_anomaly_reviewer_metadata_contract():
    agent = AnomalyReviewerAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "analytics.anomaly_reviewer"
    assert info["domain"] == "analytics"
    assert set(info["supported_intents"]) == set(['detect', 'assess', 'report'])
    assert info["read_sources"] == ['analytics.aggregate.read']

@pytest.mark.asyncio
async def test_anomaly_reviewer_rejects_unknown_intent():
    agent = AnomalyReviewerAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_anomaly_reviewer_rejects_write_mode():
    agent = AnomalyReviewerAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="detect",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
