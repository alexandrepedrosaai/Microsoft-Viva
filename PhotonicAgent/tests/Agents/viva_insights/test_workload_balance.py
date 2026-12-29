import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.viva_insights.workload_balance import WorkloadBalanceAgent

@pytest.mark.asyncio
async def test_workload_balance_metadata_contract():
    agent = WorkloadBalanceAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "viva_insights.workload_balance"
    assert info["domain"] == "viva_insights"
    assert set(info["supported_intents"]) == set(['analyze', 'compare', 'report'])
    assert info["read_sources"] == ['insights.aggregate.read']

@pytest.mark.asyncio
async def test_workload_balance_rejects_unknown_intent():
    agent = WorkloadBalanceAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_workload_balance_rejects_write_mode():
    agent = WorkloadBalanceAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="analyze",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
