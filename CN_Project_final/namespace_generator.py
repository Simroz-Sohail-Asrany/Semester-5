"""Generate a root-run Ubuntu bash script for a virtual routed chain."""
from pathlib import Path
import ipaddress
from config_generator import build_router_data


def generate_namespace_script(plan, out_path, summarize=False):
    name = plan["organization"].lower()
    prefix = f"cn16{name}"  # namespace names are unique for S/M/L
    sites = plan["sites"]
    lans = [n for n in plan["networks"] if n["kind"] == "LAN"]
    wans = [n for n in plan["networks"] if n["kind"] == "WAN"]
    lines = ["#!/usr/bin/env bash", "set -euo pipefail",
             "if [[ $EUID -ne 0 ]]; then echo 'Run with sudo'; exit 1; fi",
             "# Remove namespaces from a previous run", "if [[ ${1:-} == clean ]]; then"]
    for site in sites:
        for role in ("r", "pc"):
            lines.append(f"  ip netns del {prefix}-{role}-{site} 2>/dev/null || true")
    lines += ["  exit 0", "fi"]
    for site in sites:
        for role in ("r", "pc"):
            ns = f"{prefix}-{role}-{site}"
            lines += [f"ip netns del {ns} 2>/dev/null || true",
                      f"ip netns add {ns}", f"ip -n {ns} link set lo up"]
        r, pc = f"{prefix}-r-{site}", f"{prefix}-pc-{site}"
        lan = next(n for n in lans if n["site"] == site)
        # Interfaces are short enough for Linux 15-character limits.
        a, b = f"v{sites.index(site)}r", f"v{sites.index(site)}p"
        lines += [f"ip link add {a} type veth peer name {b}",
                  f"ip link set {a} netns {r}", f"ip link set {b} netns {pc}",
                  f"ip -n {r} link set {a} up", f"ip -n {pc} link set {b} up",
                  f"ip -n {r} addr add {lan['ipv4_addresses'][site]}/{ipaddress.ip_network(lan['ipv4_subnet']).prefixlen} dev {a}",
                  f"ip -n {pc} addr add {lan['ipv4_addresses']['PC-'+site]}/{ipaddress.ip_network(lan['ipv4_subnet']).prefixlen} dev {b}",
                  f"ip -n {r} -6 addr add {lan['ipv6_addresses'][site]}/64 dev {a}",
                  f"ip -n {pc} -6 addr add {lan['ipv6_addresses']['PC-'+site]}/64 dev {b}",
                  f"ip -n {pc} route add default via {lan['ipv4_addresses'][site]}",
                  f"ip -n {pc} -6 route add default via {lan['ipv6_addresses'][site]}",
                  f"ip netns exec {r} sysctl -qw net.ipv4.ip_forward=1",
                  f"ip netns exec {r} sysctl -qw net.ipv6.conf.all.forwarding=1"]
    for i, wan in enumerate(wans):
        left, right = wan["left"], wan["right"]
        lns, rns = f"{prefix}-r-{left}", f"{prefix}-r-{right}"
        a, b = f"w{i}l", f"w{i}r"
        lines += [f"ip link add {a} type veth peer name {b}",
                  f"ip link set {a} netns {lns}", f"ip link set {b} netns {rns}",
                  f"ip -n {lns} link set {a} up", f"ip -n {rns} link set {b} up"]
        for site, ns, dev in [(left, lns, a), (right, rns, b)]:
            lines += [f"ip -n {ns} addr add {wan['ipv4_addresses'][site]}/30 dev {dev}",
                      f"ip -n {ns} -6 addr add {wan['ipv6_addresses'][site]}/64 dev {dev}"]
        lines += [f"ip netns exec {lns} tc qdisc replace dev {a} root netem loss \"${{LOSS:-0}}%\" delay \"${{DELAY:-0}}ms\"",
                  f"ip netns exec {rns} tc qdisc replace dev {b} root netem loss \"${{LOSS:-0}}%\" delay \"${{DELAY:-0}}ms\""]
    for i, site in enumerate(sites):
        router = f"{prefix}-r-{site}"
        if summarize:
            info = build_router_data(plan, i, summarize=True)
            for route in info["routes4"]:
                prefix4 = ipaddress.ip_network(f"{route['network']}/{route['mask']}")
                lines.append(f"ip -n {router} route add {prefix4} via {route['next_hop']}")
            for route in info["routes6"]:
                lines.append(f"ip -n {router} -6 route add {route['network']} via {route['next_hop']}")
            continue
        connected = {f"LAN-{site}"}
        for wan in wans:
            if site in (wan["left"], wan["right"]):
                connected.add(wan["name"])
        for net in plan["networks"]:
            if net["name"] in connected:
                continue
            target = sites.index(net["site"] if net["kind"] == "LAN" else net["left"])
            hop = i + 1 if target > i else i - 1
            wan = wans[min(i, hop)]
            next_router = sites[hop]
            lines += [f"ip -n {router} route add {net['ipv4_subnet']} via {wan['ipv4_addresses'][next_router]}",
                      f"ip -n {router} -6 route add {net['ipv6_subnet']} via {wan['ipv6_addresses'][next_router]}"]
    lines += ["# Wait for IPv6 Duplicate Address Detection before starting reachability tests.",
              "sleep 2"]
    lines += [f"echo 'Built {plan['organization']} with {len(sites)} routers. Set LOSS/DELAY before sudo -E ./setup_network.sh'",
              "echo 'To clean up: sudo bash setup_network.sh clean'"]
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out_path.chmod(0o755)
    return out_path
