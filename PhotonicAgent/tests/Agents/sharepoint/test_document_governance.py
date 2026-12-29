import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.sharepoint.document_governance import DocumentGovernanceAgent

@pytest.mark.asyncio
async def test_document_governance_metadata_contract():
    agent = DocumentGovernanceAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "sharepoint.document_governance"
    assert info["domain"] == "sharepoint"
    assert set(info["supported_intents"]) == set(['assess', 'classify', 'report'])
    assert info["read_sources"] == ['sites.read', 'files.read']

@pytest.mark.asyncio
async def test_document_governance_rejects_unknown_intent():
    agent = DocumentGovernanceAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_document_governance_rejects_write_mode():
    agent = DocumentGovernanceAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
