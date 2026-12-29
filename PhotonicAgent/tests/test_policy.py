from m365_mesh.core.policy import GovernancePolicy
from m365_mesh.core.contracts import ActionProposal, ActionMode, RiskLevel

def proposal(mode=ActionMode.WRITE, risk=RiskLevel.HIGH):
    return ActionProposal(name="test", description="test", mode=mode, risk=risk,
                          requires_approval=True, rationale="test")

def test_read_is_allowed_without_approval():
    decision = GovernancePolicy().evaluate(proposal(ActionMode.READ, RiskLevel.LOW),
                                           actor_authorized=False)
    assert decision.allowed

def test_write_is_disabled_by_default():
    decision = GovernancePolicy().evaluate(proposal(), actor_authorized=True,
                                           approval_present=True)
    assert not decision.allowed
    assert "disabled" in decision.reason

def test_approval_is_required():
    policy = GovernancePolicy(intune_write_enabled=True)
    decision = policy.evaluate(proposal(), actor_authorized=True, approval_present=False)
    assert not decision.allowed
    assert decision.requires_approval
