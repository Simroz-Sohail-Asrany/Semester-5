from allocator import make_plan
from config_generator import build_router_data


def sample():
    return {"organization": "S", "ipv4_block": "192.168.0.0/24",
            "ipv6_block": "2001:db8:abcd::/48", "growth": 20,
            "sites": [{"name": "HQ", "hosts": 50}, {"name": "B1", "hosts": 20},
                      {"name": "B2", "hosts": 10}, {"name": "B3", "hosts": 2}]}


def test_optimized_routes_match_proposal():
    plan = make_plan(sample())
    before = build_router_data(plan, 0)
    after = build_router_data(plan, 0, summarize=True)
    assert len(before["routes4"]) == 5
    assert len(after["routes4"]) == 2
    assert {r["network"] for r in after["routes4"]} == {"192.168.0.64", "192.168.0.128"}
    end = build_router_data(plan, 3, summarize=True)
    assert len(end["routes4"]) == 1
    assert end["routes4"][0]["network"] == "0.0.0.0"
