"""Run end-to-end IPv4/IPv6 ping matrix on an already-built Ubuntu namespace lab."""
from pathlib import Path
import argparse
import csv
import json
import re
import subprocess


def ping_matrix(plan, repeats=2, output=None, verbose=True):
    prefix = "cn16" + plan["organization"].lower()
    lans = {n["site"]: n for n in plan["networks"] if n["kind"] == "LAN"}
    records = []
    for version in (4, 6):
        for src in plan["sites"]:
            for dst in plan["sites"]:
                if src == dst:
                    continue
                addr = lans[dst][f"ipv{version}_addresses"][f"PC-{dst}"]
                cmd = ["ip", "netns", "exec", f"{prefix}-pc-{src}",
                       "ping", "-n", "-4" if version == 4 else "-6",
                       "-c", str(repeats), "-W", "1", addr]
                result = subprocess.run(cmd, capture_output=True, text=True)
                match = re.search(r"(\d+) packets transmitted, (\d+)(?: packets)? received", result.stdout)
                tx, rx = (int(match[1]), int(match[2])) if match else (repeats, 0)
                passed = rx == tx == repeats
                records.append({"protocol": f"IPv{version}", "source": src,
                                "destination": dst, "sent": tx, "received": rx,
                                "passed": passed})
                if verbose:
                    print(f"IPv{version}: {src} -> {dst}: {rx}/{tx} replies")
    for protocol in ("IPv4", "IPv6"):
        relevant = [r for r in records if r["protocol"] == protocol]
        ok = sum(r["passed"] for r in relevant)
        sent = sum(r["sent"] for r in relevant)
        received = sum(r["received"] for r in relevant)
        print(f"{protocol}: {ok}/{len(relevant)} fully successful pairs; "
              f"echo reception {received}/{sent} ({received/sent:.1%})")
    if output:
        dest = Path(output)
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
    return records


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("plan_json")
    cli.add_argument("--repeats", type=int, default=2)
    cli.add_argument("--output", default="results/ping_matrix.csv")
    args = cli.parse_args()
    if args.repeats < 1:
        cli.error("--repeats must be >= 1")
    with open(args.plan_json, encoding="utf-8") as stream:
        ping_matrix(json.load(stream), args.repeats, args.output)
