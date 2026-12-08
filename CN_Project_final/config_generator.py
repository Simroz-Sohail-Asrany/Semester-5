"""Render per-router Cisco IOS config text with Jinja2."""
from pathlib import Path
import ipaddress
from jinja2 import Environment, FileSystemLoader


def build_router_data(plan, idx, summarize=False):
    names = plan["sites"]
    me = names[idx]
    lans = {n["site"]: n for n in plan["networks"] if n["kind"] == "LAN"}
    wans = [n for n in plan["networks"] if n["kind"] == "WAN"]
    # Cisco 2911: Gi0/0 upstream, Gi0/1 downstream, Gi0/2 LAN.
    ifaces = []
    connected = set()
    for wan_index, wan in enumerate(wans):
        if me not in (wan["left"], wan["right"]):
            continue
        is_upstream = wan["right"] == me
        iface = "GigabitEthernet0/0" if is_upstream else "GigabitEthernet0/1"
        connected.add(wan["name"])
        ifaces.append({"name": iface, "description": wan["name"],
                       "ipv4": wan["ipv4_addresses"][me],
                       "ipv6": wan["ipv6_addresses"][me], "mask": "255.255.255.252"})
    lan = lans[me]
    connected.add(lan["name"])
    ifaces.append({"name": "GigabitEthernet0/2", "description": lan["name"],
                   "ipv4": lan["ipv4_addresses"][me],
                   "ipv6": lan["ipv6_addresses"][me],
                   "mask": str(ipaddress.ip_network(lan["ipv4_subnet"]).netmask)})
    routes4, routes6 = [], []
    for net in plan["networks"]:
        if net["name"] in connected:
            continue
        if net["kind"] == "LAN":
            target_index = names.index(net["site"])
        else:
            target_index = names.index(net["left"])  # a WAN's left router is a member
        toward = idx + 1 if target_index > idx else idx - 1
        wan = wans[min(idx, toward)]
        next_router = names[toward]
        v4net = ipaddress.ip_network(net["ipv4_subnet"])
        routes4.append({"network": str(v4net.network_address), "mask": str(v4net.netmask),
                        "next_hop": wan["ipv4_addresses"][next_router]})
        routes6.append({"network": net["ipv6_subnet"],
                        "next_hop": wan["ipv6_addresses"][next_router]})
    if summarize and idx == len(names) - 1:
        # A chain's last router reaches everything else through its sole upstream neighbor.
        wan = wans[-1]
        upstream = names[-2]
        routes4 = [{"network": "0.0.0.0", "mask": "0.0.0.0", "next_hop": wan["ipv4_addresses"][upstream]}]
        routes6 = [{"network": "::/0", "next_hop": wan["ipv6_addresses"][upstream]}]
    elif summarize and idx == 0:
        # Summarize downstream reachable subnets without creating a broad default route.
        # Range summarization may include unused addresses, but more specific connected
        # routes take precedence. Suitable for this single-path chain topology.
        remote = [ipaddress.ip_network(n["ipv4_subnet"]) for n in plan["networks"]
                  if n["name"] not in connected]
        low = min(int(n.network_address) for n in remote)
        high = max(int(n.broadcast_address) for n in remote)
        candidates = list(ipaddress.summarize_address_range(ipaddress.IPv4Address(low),
                                                            ipaddress.IPv4Address(high)))
        # For the proposal's organization S this yields 192.168.0.64/26 + 128/30.
        next4 = wans[0]["ipv4_addresses"][names[1]]
        routes4 = [{"network": str(n.network_address), "mask": str(n.netmask),
                    "next_hop": next4} for n in candidates]
        # IPv6 site blocks are nibble-aligned and can be summarized independently.
        next6 = wans[0]["ipv6_addresses"][names[1]]
        remote6 = [ipaddress.ip_network(n["ipv6_subnet"]) for n in plan["networks"]
                   if n["name"] not in connected]
        routes6 = [{"network": str(n), "next_hop": next6}
                   for n in ipaddress.collapse_addresses(remote6)]
    return {"name": me, "interfaces": ifaces, "routes4": routes4, "routes6": routes6}


def generate_configs(plan, output_dir, summarize=False):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    env = Environment(loader=FileSystemLoader(Path(__file__).parent / "templates"),
                      trim_blocks=True, lstrip_blocks=True)
    template = env.get_template("router_template.j2")
    files = []
    for i, router in enumerate(plan["sites"]):
        content = template.render(**build_router_data(plan, i, summarize=summarize))
        target = output_dir / f"{router}.txt"
        target.write_text(content, encoding="utf-8")
        files.append(target)
    return files
