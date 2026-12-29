import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.analytics.kpi_narrator import KpiNarratorAgent

@pytest.mark.asyncio
async def test_kpi_narrator_metadata_contract():
    agent = KpiNarratorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "analytics.kpi_narrator"
    assert info["domain"] == "analytics"
    assert set(info["supported_intents"]) == set(['summarize', 'compare', 'report'])
    assert info["read_sources"] == ['analytics.aggregate.read']

@pytest.mark.asyncio
async def test_kpi_narrator_rejects_unknown_intent():
    agent = KpiNarratorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_kpi_narrator_rejects_write_mode():
    agent = KpiNarratorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="summarize",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
