import pytest
from m365_mesh.core.policies.viva.minimum_aggregate_cohort import evaluate_minimum_aggregate_cohort
from m365_mesh.core.policies.intune.device_age_days import evaluate_device_age_days

def test_minimum_cohort_policy():
    result = evaluate_minimum_aggregate_cohort(4, 10)
    assert result["within_policy"] is True
    assert result["requires_human_review"] is False

def test_stale_device_policy():
    result = evaluate_device_age_days(220, 180)
    assert result["within_policy"] is False
    assert result["requires_human_review"] is True

def test_negative_observation_is_rejected():
    with pytest.raises(ValueError):
        evaluate_device_age_days(-1, 180)
