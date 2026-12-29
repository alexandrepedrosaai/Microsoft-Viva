import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.workflow.process_auditor import ProcessAuditorAgent

@pytest.mark.asyncio
async def test_process_auditor_metadata_contract():
    agent = ProcessAuditorAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "workflow.process_auditor"
    assert info["domain"] == "workflow"
    assert set(info["supported_intents"]) == set(['audit', 'assess', 'report'])
    assert info["read_sources"] == ['workflow.read']

@pytest.mark.asyncio
async def test_process_auditor_rejects_unknown_intent():
    agent = ProcessAuditorAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_process_auditor_rejects_write_mode():
    agent = ProcessAuditorAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="audit",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
