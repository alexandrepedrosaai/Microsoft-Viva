import pytest
from m365_mesh.core.contracts import AgentRequest, ActionMode, TaskStatus
from m365_mesh.agents.security.phishing_review import PhishingReviewAgent

@pytest.mark.asyncio
async def test_phishing_review_metadata_contract():
    agent = PhishingReviewAgent()
    info = agent.explain_capability()
    assert info["agent_id"] == "security.phishing_review"
    assert info["domain"] == "security"
    assert set(info["supported_intents"]) == set(['triage', 'classify', 'recommend'])
    assert info["read_sources"] == ['security.mail.read']

@pytest.mark.asyncio
async def test_phishing_review_rejects_unknown_intent():
    agent = PhishingReviewAgent()
    result = await agent.run(AgentRequest(actor_id="test-operator", intent="unsupported"))
    assert result.status == TaskStatus.REJECTED

@pytest.mark.asyncio
async def test_phishing_review_rejects_write_mode():
    agent = PhishingReviewAgent()
    result = await agent.run(AgentRequest(
        actor_id="test-operator", intent="triage",
        requested_mode=ActionMode.WRITE
    ))
    assert result.status == TaskStatus.REJECTED
