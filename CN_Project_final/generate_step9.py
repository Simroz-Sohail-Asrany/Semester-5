
import pandas as pd
import os

folder = "results/experiments"

files = [
    "S_explicit_runs.csv",
    "S_summarized_runs.csv",
    "M_explicit_runs.csv",
    "L_explicit_runs.csv"
]

data = []

for filename in files:
    path = os.path.join(folder, filename)

    if not os.path.exists(path):
        print("File not found:", path)
        continue

    df = pd.read_csv(path)

    # Group by organization, routing method,
    # packet loss and IP protocol.
    grouped = df.groupby(
        ["organization", "routes", "loss_pct", "protocol"]
    )

    for key, group in grouped:
        organization, routes, loss, protocol = key

        total_successful = group["pairs_successful"].sum()
        total_pairs = group["pairs_total"].sum()

        total_sent = group["echo_sent"].sum()
        total_received = group["echo_received"].sum()

        success_rate = (
            total_received / total_sent * 100
            if total_sent else 0
        )

        run_rates = (
            group["echo_success_pct"]
            .astype(float)
        )

        mean_rate = run_rates.mean()
        std_rate = run_rates.std()

        data.append([
            organization,
            routes,
            loss,
            protocol,
            len(group),
            total_successful,
            total_pairs,
            total_sent,
            total_received,
            round(success_rate, 2),
            round(mean_rate, 2),
            round(std_rate, 2) if pd.notna(std_rate) else 0
        ])

columns = [
    "Organization",
    "Routes",
    "Loss_Percent",
    "Protocol",
    "Number_of_Runs",
    "Successful_Pairs",
    "Total_Pairs",
    "Echo_Sent",
    "Echo_Received",
    "Overall_Success_Percent",
    "Mean_Run_Success_Percent",
    "Std_Dev_Percent"
]

result = pd.DataFrame(data, columns=columns)

os.makedirs("results", exist_ok=True)

result.to_csv(
    "results/reachability_summary.csv",
    index=False
)

print("\nReachability Summary:")
print(result.to_string(index=False))

print("\nSaved: results/reachability_summary.csv")
