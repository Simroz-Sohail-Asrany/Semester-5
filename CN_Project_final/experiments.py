"""Rebuild Ubuntu namespace lab and measure three controlled network conditions."""
import argparse
import csv
import json
import os
from pathlib import Path
import statistics
import subprocess
import sys
from test_network import ping_matrix


def experiment(org, mode, runs, repeats, output_dir):
    base = Path("generated_configs") / org
    with (base / "plan.json").open(encoding="utf-8") as f:
        plan = json.load(f)
    script = base / ("setup_network_summarized.sh" if mode == "summarized" else "setup_network.sh")
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    details = []
    try:
        for loss, delay in [(0, 0), (2, 0), (5, 0)]:
            for run in range(1, runs + 1):
                print(f"\n== {org}, {mode}, loss={loss}%, delay={delay}ms, run={run} ==", flush=True)
                env = dict(os.environ, LOSS=str(loss), DELAY=str(delay))
                subprocess.run(["bash", str(script)], env=env, check=True)
                records = ping_matrix(plan, repeats,
                                      output_dir / f"{org}_{mode}_loss{loss}_run{run}.csv",
                                      verbose=False)
                for protocol in ("IPv4", "IPv6"):
                    group = [x for x in records if x["protocol"] == protocol]
                    sent = sum(x["sent"] for x in group)
                    received = sum(x["received"] for x in group)
                    details.append({"organization": org, "routes": mode,
                                    "loss_pct": loss, "delay_ms_per_direction": delay,
                                    "run": run, "protocol": protocol,
                                    "pairs_successful": sum(x["passed"] for x in group),
                                    "pairs_total": len(group), "echo_sent": sent,
                                    "echo_received": received,
                                    "echo_success_pct": round(100 * received / sent, 2)})
    finally:
        subprocess.run(["bash", str(script), "clean"], check=False)
    with (output_dir / f"{org}_{mode}_runs.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(details[0]))
        writer.writeheader()
        writer.writerows(details)
    summaries = []
    for loss in (0, 2, 5):
        for protocol in ("IPv4", "IPv6"):
            xs = [d["echo_success_pct"] for d in details if d["loss_pct"] == loss and d["protocol"] == protocol]
            summaries.append({"organization": org, "routes": mode, "loss_pct": loss,
                              "protocol": protocol, "runs": len(xs),
                              "mean_echo_success_pct": round(statistics.mean(xs), 2),
                              "stdev_echo_success_pct": round(statistics.stdev(xs), 2) if len(xs) > 1 else 0})
    with (output_dir / f"{org}_{mode}_summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)
    for row in summaries:
        print(row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run experiments as root on Ubuntu")
    parser.add_argument("--org", choices=["S", "M", "L"], default="S")
    parser.add_argument("--routes", choices=["explicit", "summarized"], default="explicit")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--pings", type=int, default=3)
    parser.add_argument("--output", default="results/experiments")
    args = parser.parse_args()
    if args.runs < 3 or args.pings < 1:
        parser.error("At least three independent runs required; pings >= 1")
    if os.geteuid() != 0:
        sys.exit("Run with sudo on Ubuntu")
    experiment(args.org, args.routes, args.runs, args.pings, args.output)
