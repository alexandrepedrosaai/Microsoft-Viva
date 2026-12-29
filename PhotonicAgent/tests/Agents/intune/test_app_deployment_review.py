import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.intune.app_deployment_review import ApplicationDeploymentAgent

@pytest.mark.asyncio
async def test_app_deployment_review_metadata_contract():
    agent = ApplicationDeploymentAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "intune.app_deployment_review"
    assert info["domain"] == "intune"
    assert set(info["supported_intents"]) == set(['assess', 'plan', 'validate'])
    assert info["read_sources"] == ['device.read.all', 'app.read']

@pytest.mark.asyncio
async def test_app_deployment_review_rejects_unknown_intent():
    agent = ApplicationDeploymentAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_app_deployment_review_rejects_write_mode():
    agent = ApplicationDeploymentAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="assess",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
