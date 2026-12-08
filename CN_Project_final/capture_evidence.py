"""Generate real packet traces (requires root Ubuntu namespace lab already built)."""
import argparse
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import time


def execute_capture(plan, output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    org = plan["organization"].lower()
    prefix = "cn16" + org
    names = plan["sites"]
    lans = {n["site"]: n for n in plan["networks"] if n["kind"] == "LAN"}
    src, dst = names[0], names[-1]
    pc_src = f"{prefix}-pc-{src}"
    router_src = f"{prefix}-r-{src}"
    dest4 = lans[dst]["ipv4_addresses"][f"PC-{dst}"]
    dest6 = lans[dst]["ipv6_addresses"][f"PC-{dst}"]
    # Linux veth names (see namespace_generator.py).
    cases = [
        ("icmp_route", router_src, "w0l", ["ip", "netns", "exec", pc_src, "ping", "-4", "-c", "3", "-W", "1", dest4]),
        ("arp_and_icmp", pc_src, "v0p", ["ip", "netns", "exec", pc_src, "ping", "-4", "-c", "2", "-W", "1", lans[src]["ipv4_addresses"][src]]),
        ("ndp_and_icmpv6", pc_src, "v0p", ["ip", "netns", "exec", pc_src, "ping", "-6", "-c", "2", "-W", "1", lans[src]["ipv6_addresses"][src]]),
    ]
    if shutil.which("tcpdump") is None:
        raise RuntimeError("Install tcpdump")
    for title, ns, iface, command in cases:
        if title == "arp_and_icmp":
            subprocess.run(["ip", "netns", "exec", ns, "ip", "neigh", "flush", "dev", iface], check=True)
        elif title == "ndp_and_icmpv6":
            subprocess.run(["ip", "netns", "exec", ns, "ip", "-6", "neigh", "flush", "dev", iface], check=True)
        pcap = output / f"{org}_{title}.pcap"
        proc = subprocess.Popen(["ip", "netns", "exec", ns, "tcpdump", "-i", iface,
                                 "-U", "-s", "0", "-w", str(pcap)],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            time.sleep(1)
            subprocess.run(command, check=False)
            time.sleep(1)
        finally:
            proc.send_signal(signal.SIGINT)
            proc.wait(timeout=10)
        if shutil.which("editcap"):
            pcapng = output / f"{org}_{title}.pcapng"
            subprocess.run(["editcap", "-F", "pcapng", str(pcap), str(pcapng)], check=True)
            print(f"Saved: {pcapng}")
        else:
            print(f"Saved: {pcap} (install wireshark-common/editcap to convert to pcapng)")
    # One controlled unreachable example: remove a specific HQ route then restore it.
    # We do NOT alter your lab automatically: follow README instructions for negative test.
    print("For ICMP destination unreachable evidence, see README negative-route test.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("plan_json")
    parser.add_argument("--output", default="captures")
    args = parser.parse_args()
    if os.geteuid() != 0:
        parser.error("Must run with sudo on Ubuntu")
    with open(args.plan_json, encoding="utf-8") as f:
        execute_capture(json.load(f), args.output)
