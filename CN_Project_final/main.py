"""Main entry point for the IPv4/IPv6 address planner."""
from pathlib import Path
import argparse
import csv
import json
from allocator import make_plan
from config_generator import generate_configs
from namespace_generator import generate_namespace_script
from metrics import plan_metrics, benchmark
from config_generator import build_router_data


def run(input_file, output_root="generated_configs"):
    with open(input_file, encoding="utf-8") as f:
        data = json.load(f)
    plan = make_plan(data)
    dest = Path(output_root) / plan["organization"]
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "plan.json").write_text(json.dumps(plan, indent=2), encoding="utf-8")
    with (dest / "addressing_plan.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "IPv4 subnet", "IPv6 subnet", "IPv4 addresses", "IPv6 addresses"])
        for net in plan["networks"]:
            writer.writerow([net["name"], net["ipv4_subnet"], net["ipv6_subnet"],
                             json.dumps(net["ipv4_addresses"]), json.dumps(net["ipv6_addresses"])])
    generate_configs(plan, dest / "ios")
    generate_configs(plan, dest / "ios_summarized", summarize=True)
    generate_namespace_script(plan, dest / "setup_network.sh")
    generate_namespace_script(plan, dest / "setup_network_summarized.sh", summarize=True)
    route_details = {}
    for i, site in enumerate(plan["sites"]):
        orig = build_router_data(plan, i)
        summary = build_router_data(plan, i, summarize=True)
        route_details[site] = {"ipv4_before": len(orig["routes4"]),
                               "ipv4_after": len(summary["routes4"]),
                               "ipv6_before": len(orig["routes6"]),
                               "ipv6_after": len(summary["routes6"])}
    results = {**plan_metrics(plan), **benchmark(data), "route_counts": route_details}
    (dest / "metrics.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Generated files in: {dest}")
    for net in plan["networks"]:
        print(f"{net['name']:12} {net['ipv4_subnet']:20} {net['ipv6_subnet']}")
    print("Address utilization:", results["vlsm_utilization_pct"], "%")
    print("Fixed-length plan fits block:", results["fixed_fits_block"])
    return plan


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", help="Path to input JSON")
    parser.add_argument("--output", default="generated_configs")
    args = parser.parse_args()
    run(args.input, args.output)
