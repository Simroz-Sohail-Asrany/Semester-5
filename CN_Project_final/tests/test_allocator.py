"""Unit tests: run from project root with python -m pytest -q."""
import json
from pathlib import Path
import pytest
from allocator import make_plan


ROOT = Path(__file__).resolve().parents[1]


def sample():
    return json.loads((ROOT / "inputs/organization_s.json").read_text())


def test_small_plan_matches_proposal():
    plan = make_plan(sample())
    mapping = {x["name"]: x["ipv4_subnet"] for x in plan["networks"]}
    assert mapping == {
        "LAN-HQ": "192.168.0.0/26", "LAN-B1": "192.168.0.64/27",
        "LAN-B2": "192.168.0.96/28", "LAN-B3": "192.168.0.112/29",
        "WAN1": "192.168.0.120/30", "WAN2": "192.168.0.124/30",
        "WAN3": "192.168.0.128/30"}


def test_small_block_rejected():
    data = sample()
    data["ipv4_block"] = "192.168.0.0/25"
    with pytest.raises(ValueError, match="Insufficient"):
        make_plan(data)


def test_overlap_rejected():
    data = sample()
    data["manual_subnets"] = ["192.168.0.0/26"]
    with pytest.raises(ValueError, match="Overlapping"):
        make_plan(data)


def test_ipv6_unique():
    plan = make_plan(sample())
    nets = [n["ipv6_subnet"] for n in plan["networks"]]
    assert len(nets) == len(set(nets))
