
import csv
import statistics
import matplotlib.pyplot as plt
import os

# The two experiment files
files = {
    "Python DNS Cache": "dns_results.csv",
    "Windows DNS Lookup": "windows_dns_results.csv"
}

summary = []

for experiment_name, filename in files.items():

    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        continue

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        rows = list(reader)

    if not rows:
        print(f"No data found in {filename}")
        continue

    # Calculate averages for each domain
    domains = sorted(set(row["Domain"] for row in rows))

    for domain in domains:

        domain_rows = [
            row for row in rows
            if row["Domain"] == domain
        ]

        cold_values = [
            float(row["Cold Lookup (ms)"])
            for row in domain_rows
        ]

        warm_values = [
            float(row["Warm Lookup (ms)"])
            for row in domain_rows
        ]

        cold_average = statistics.mean(cold_values)
        warm_average = statistics.mean(warm_values)

        reduction = (
            (cold_average - warm_average)
            / cold_average
        ) * 100

        summary.append({
            "Experiment": experiment_name,
            "Domain": domain,
            "Cold Average (ms)": round(cold_average, 3),
            "Warm Average (ms)": round(warm_average, 3),
            "Reduction (%)": round(reduction, 2)
        })

        print("\nExperiment:", experiment_name)
        print("Domain:", domain)
        print("Cold average:", round(cold_average, 3), "ms")
        print("Warm average:", round(warm_average, 3), "ms")
        print("Reduction:", round(reduction, 2), "%")


# Save summary results
if summary:
    with open("dns_summary.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "Experiment",
            "Domain",
            "Cold Average (ms)",
            "Warm Average (ms)",
            "Reduction (%)"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary)

    print("\nSummary saved as dns_summary.csv")


    # Create separate graphs for each experiment
    for experiment_name in files:

        experiment_data = [
            item for item in summary
            if item["Experiment"] == experiment_name
        ]

        if not experiment_data:
            continue

        domains = [item["Domain"] for item in experiment_data]
        cold = [item["Cold Average (ms)"] for item in experiment_data]
        warm = [item["Warm Average (ms)"] for item in experiment_data]

        x = range(len(domains))
        width = 0.35

        plt.figure(figsize=(9, 5))

        plt.bar(
            [i - width / 2 for i in x],
            cold,
            width,
            label="First Lookup"
        )

        plt.bar(
            [i + width / 2 for i in x],
            warm,
            width,
            label="Repeated Lookup"
        )

        plt.xlabel("Domain Name")
        plt.ylabel("Average Resolution Time (ms)")
        plt.title(experiment_name + " - DNS Resolution Time")
        plt.xticks(list(x), domains)
        plt.legend()
        plt.grid(axis="y", alpha=0.3)
        plt.tight_layout()

        graph_name = (
            experiment_name.lower()
            .replace(" ", "_")
            + "_graph.png"
        )

        plt.savefig(graph_name, dpi=300)
        plt.show()

        print("Graph saved:", graph_name)
