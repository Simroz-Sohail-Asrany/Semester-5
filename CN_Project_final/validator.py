"""Checks allocations and user-provided network requirements."""
import ipaddress


def validate_input(data):
    if not data.get("sites") or len(data["sites"]) < 2:
        raise ValueError("At least two sites are required")
    names = [site["name"] for site in data["sites"]]
    if len(names) != len(set(names)):
        raise ValueError("Site names must be unique")
    if names[0] != "HQ":
        raise ValueError("First site must be named HQ")
    if any(not name.replace("_", "").isalnum() for name in names):
        raise ValueError("Use letters, numbers and underscores in site names")
    if any(not isinstance(s["hosts"], int) or isinstance(s["hosts"], bool) or s["hosts"] < 1 for s in data["sites"]):
        raise ValueError("Host counts must be positive integers")
    growth = data.get("growth", 20)
    if not isinstance(growth, (int, float)) or not 0 <= growth <= 1000:
        raise ValueError("Growth must be between 0 and 1000 percent")
    v4 = ipaddress.ip_network(data["ipv4_block"], strict=True)
    v6 = ipaddress.ip_network(data["ipv6_block"], strict=True)
    if v4.version != 4 or v6.version != 6 or v6.prefixlen != 48:
        raise ValueError("Supply an IPv4 block and an IPv6 /48 block")
    if len(names) > 255:
        raise ValueError("The /48 site allocation supports at most 255 sites here")
    if any(key in data for key in ("manual_subnets", "reserved_subnets")):
        for text in data.get("manual_subnets", []) + data.get("reserved_subnets", []):
            candidate = ipaddress.ip_network(text, strict=True)
            if candidate.version != 4 or not candidate.subnet_of(v4):
                raise ValueError(f"Manual/reserved subnet outside IPv4 block: {text}")
    return v4, v6


def validate_allocations(data, plan):
    v4 = ipaddress.ip_network(data["ipv4_block"])
    v6 = ipaddress.ip_network(data["ipv6_block"])
    allocated4 = [ipaddress.ip_network(net["ipv4_subnet"]) for net in plan["networks"]]
    allocated6 = [ipaddress.ip_network(net["ipv6_subnet"]) for net in plan["networks"]]
    for nets, parent in [(allocated4, v4), (allocated6, v6)]:
        for i, net in enumerate(nets):
            if not net.subnet_of(parent):
                raise ValueError(f"Allocated {net} exceeds parent block")
            if any(net.overlaps(other) for other in nets[:i]):
                raise ValueError(f"Overlapping subnets: {net}")
    reserved = [ipaddress.ip_network(text) for text in data.get("manual_subnets", []) + data.get("reserved_subnets", [])]
    for i, r in enumerate(reserved):
        if any(r.overlaps(x) for x in reserved[:i] + allocated4):
            raise ValueError(f"Overlapping manual/reserved subnet: {r}")
    for net in plan["networks"]:
        v4net = ipaddress.ip_network(net["ipv4_subnet"])
        v6net = ipaddress.ip_network(net["ipv6_subnet"])
        for addr in net["ipv4_addresses"].values():
            if ipaddress.ip_address(addr) not in v4net:
                raise ValueError(f"IPv4 host address {addr} outside {v4net}")
        for addr in net["ipv6_addresses"].values():
            if ipaddress.ip_address(addr) not in v6net:
                raise ValueError(f"IPv6 host address {addr} outside {v6net}")
    return True
