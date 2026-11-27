"""Tests for non-destructive TM Second Brain integration."""

from tm_forge.contracts import RuntimeTarget
from tm_forge.memory_bridge import SecondBrainBridge


class FakeSecondBrainAPI:
    def __init__(self) -> None:
        self.writes = []

    def remember(self, title: str, body: str, **kwargs):
        self.writes.append((title, body, kwargs))
        return {"id": "mem-001", "status": "ok"}

    def recall(self, **kwargs):
        return []

    def search(self, query: str, **kwargs):
        return []


def test_second_brain_namespace_isolation() -> None:
    b_ag = SecondBrainBridge(RuntimeTarget.ANTIGRAVITY)
    b_hc = SecondBrainBridge(RuntimeTarget.HERMES_CORE)
    b_hd = SecondBrainBridge(RuntimeTarget.HERMES_DESKTOP)

    assert b_ag.namespace == "antigravity"
    assert b_hc.namespace == "main-hermes"
    assert b_hd.namespace == "desktop-hermes"

    b_ag.remember("Arch note", "Use adapters", project="TM-Agentic-Forge", source_agent="architect")
    assert len(b_ag.recall(project="TM-Agentic-Forge")) == 1
    assert len(b_hc.recall(project="TM-Agentic-Forge")) == 0
    assert len(b_ag.search("adapters")) == 1


def test_second_brain_direct_api_delegation() -> None:
    fake_api = FakeSecondBrainAPI()
    bridge = SecondBrainBridge(RuntimeTarget.HERMES_CORE, memory_api=fake_api)
    res = bridge.remember("Runbook", "Verify backup", project="ops", source_agent="hermes-core")
    assert res["status"] == "delegated"
    assert fake_api.writes[0][2]["platforms"] == ["main-hermes"]
