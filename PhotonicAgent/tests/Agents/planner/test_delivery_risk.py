import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.planner.delivery_risk import DeliveryRiskAgent

@pytest.mark.asyncio
async def test_delivery_risk_metadata_contract():
    agent = DeliveryRiskAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "planner.delivery_risk"
    assert info["domain"] == "planner"
    assert set(info["supported_intents"]) == set(['assess', 'prioritize', 'report'])
    assert info["read_sources"] == ['planner.read', 'teams.read']

@pytest.mark.asyncio
async def test_delivery_risk_rejects_unknown_intent():
    agent = DeliveryRiskAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_delivery_risk_rejects_write_mode():
    agent = DeliveryRiskAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
