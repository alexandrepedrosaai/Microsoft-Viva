from m365_mesh.agents.loader import build_registry, describe_agents

def test_registry_has_catalogued_agents():
    registry = build_registry()
    assert len(registry.list_ids()) >= 60
    assert "intune.device_inventory" in registry.list_ids()
    assert "viva_insights.collaboration_patterns" in registry.list_ids()

def test_catalog_has_unique_ids():
    ids = [item["id"] for item in describe_agents()]
    assert len(ids) == len(set(ids))
