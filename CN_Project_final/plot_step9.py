
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("results/reachability_summary.csv")

os.makedirs("results", exist_ok=True)

# Plot reachability for each organization and protocol.
for org in df["Organization"].unique():

    org_data = df[df["Organization"] == org]

    plt.figure(figsize=(8, 5))

    for protocol in org_data["Protocol"].unique():

        protocol_data = org_data[
            org_data["Protocol"] == protocol
        ].sort_values("Loss_Percent")

        plt.plot(
            protocol_data["Loss_Percent"],
            protocol_data["Overall_Success_Percent"],
            marker="o",
            label=protocol
        )

    plt.title(f"Reachability vs Packet Loss - Organization {org}")
    plt.xlabel("Packet Loss (%)")
    plt.ylabel("Successful Echo Replies (%)")
    plt.ylim(0, 105)
    plt.xticks(sorted(org_data["Loss_Percent"].unique()))
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    output = f"results/{org}_loss_experiment_chart.png"
    plt.savefig(output, dpi=300)
    plt.close()

    print("Saved:", output)

