"""Calculate addressing metrics and write a simple CSV summary."""
from pathlib import Path
import csv
import ipaddress
import math
import statistics
import time
from allocator import make_plan


def plan_metrics(plan):
    nets = plan["networks"]
    required = sum(n["required"] for n in nets)
    allocated = sum(ipaddress.ip_network(n["ipv4_subnet"]).num_addresses for n in nets)
    largest = max(n["required"] for n in nets)
    fixed_size = 1 << max(2, math.ceil(math.log2(largest + 2)))
    fixed_allocated = fixed_size * len(nets)
    block_size = ipaddress.ip_network(plan["ipv4_block"]).num_addresses
    return {"organization": plan["organization"], "subnets": len(nets),
            "required": required, "vlsm_allocated": allocated,
            "vlsm_waste": allocated - required,
            "vlsm_utilization_pct": round(required / allocated * 100, 2),
            "fixed_allocated": fixed_allocated,
            "fixed_waste": fixed_allocated - required,
            "fixed_utilization_pct": round(required / fixed_allocated * 100, 2),
            "fixed_fits_block": fixed_allocated <= block_size}


def benchmark(data, runs=10):
    times = []
    for _ in range(runs):
        begin = time.perf_counter()
        make_plan(data)
        times.append((time.perf_counter() - begin) * 1000)
    return {"allocation_ms_mean": round(statistics.mean(times), 3),
            "allocation_ms_stdev": round(statistics.stdev(times), 3) if runs > 1 else 0}


def save_metrics(records, filename):
    output = Path(filename)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    return output


def plot_utilization(records, output):
    """Optional chart, requires matplotlib."""
    import matplotlib.pyplot as plt
    names = [r["organization"] for r in records]
    x = list(range(len(records)))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar([i - .18 for i in x], [r["vlsm_utilization_pct"] for r in records], .35, label="VLSM")
    ax.bar([i + .18 for i in x], [r["fixed_utilization_pct"] for r in records], .35, label="Fixed")
    ax.set_xticks(x, names)
    ax.set_ylabel("Utilization (%)")
    ax.set_ylim(0, 100)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output)
    plt.close(fig)
