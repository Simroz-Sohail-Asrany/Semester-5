"""Summarize addressing metrics for S/M/L and produce comparison chart."""
import csv
import json
from pathlib import Path
from metrics import plot_utilization


def main():
    rows = []
    for org in ("S", "M", "L"):
        file = Path("generated_configs") / org / "metrics.json"
        with file.open(encoding="utf-8") as f:
            data = json.load(f)
        rows.append({k: v for k, v in data.items() if k != "route_counts"})
    output = Path("results")
    output.mkdir(exist_ok=True)
    with (output / "address_metrics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    plot_utilization(rows, output / "utilization.png")
    print("Wrote results/address_metrics.csv and results/utilization.png")
    for row in rows:
        print(row["organization"], "VLSM utilization", row["vlsm_utilization_pct"], "%")


if __name__ == "__main__":
    main()
