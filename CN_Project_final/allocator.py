"""Largest-first IPv4 VLSM and /48 -> site /56 -> network /64 IPv6 planner."""
import ipaddress
import math
from validator import validate_input, validate_allocations


def usable_required(hosts, growth):
    return math.ceil(hosts * (1 + growth / 100)) + 1  # includes router gateway


def prefix_for_usable(usable):
    bits = max(2, math.ceil(math.log2(usable + 2)))  # network and broadcast
    return 32 - bits


def allocate_ipv4(block, requirements):
    """Allocate ordered (name, usable_hosts) requests within an IPv4 block."""
    parent = ipaddress.ip_network(block)
    cursor = int(parent.network_address)
    end = int(parent.broadcast_address)
    answer = {}
    for name, required in sorted(requirements, key=lambda x: (-x[1], x[0])):
        prefix = prefix_for_usable(required)
        if prefix < parent.prefixlen:
            raise ValueError(f"Insufficient IPv4 space for {name}")
        size = 1 << (32 - prefix)
        cursor = ((cursor + size - 1) // size) * size
        if cursor + size - 1 > end:
            raise ValueError(f"Insufficient IPv4 space for {name}")
        network = ipaddress.ip_network((cursor, prefix))
        answer[name] = network
        cursor += size
    return answer


def make_plan(data):
    v4, v6 = validate_input(data)
    sites = data["sites"]
    growth = data.get("growth", 20)
    names = [site["name"] for site in sites]
    requirements = [(f"LAN-{s['name']}", usable_required(s["hosts"], growth)) for s in sites]
    requirements += [(f"WAN{i}", 2) for i in range(1, len(sites))]
    ipv4 = allocate_ipv4(v4, requirements)
    # Reserve the final nibble-aligned /56 of the /48 for WAN /64 networks.
    # Site blocks start with :0000::/56, :0100::/56, etc.
    ipv6_base = int(v6.network_address)
    networks = []
    for i, site in enumerate(sites):
        name = f"LAN-{site['name']}"
        lan4 = ipv4[name]
        lan6 = ipaddress.ip_network((ipv6_base + (i << 72), 64))
        networks.append({
            "name": name, "kind": "LAN", "site": site["name"],
            "hosts": site["hosts"], "required": usable_required(site["hosts"], growth),
            "ipv4_subnet": str(lan4), "ipv6_subnet": str(lan6),
            "ipv4_addresses": {site["name"]: str(lan4.network_address + 1),
                               f"PC-{site['name']}": str(lan4.network_address + 2)},
            "ipv6_addresses": {site["name"]: str(lan6.network_address + 1),
                               f"PC-{site['name']}": str(lan6.network_address + 16)}
        })
    for i in range(len(sites) - 1):
        name = f"WAN{i+1}"
        net4 = ipv4[name]
        net6 = ipaddress.ip_network((ipv6_base + (255 << 72) + (i << 64), 64))
        a, b = names[i], names[i+1]
        networks.append({
            "name": name, "kind": "WAN", "left": a, "right": b, "required": 2,
            "ipv4_subnet": str(net4), "ipv6_subnet": str(net6),
            "ipv4_addresses": {a: str(net4.network_address + 1), b: str(net4.network_address + 2)},
            "ipv6_addresses": {a: str(net6.network_address + 1), b: str(net6.network_address + 2)}
        })
    plan = {"organization": data["organization"], "growth": growth,
            "ipv4_block": str(v4), "ipv6_block": str(v6), "sites": names,
            "networks": networks}
    validate_allocations(data, plan)
    return plan
