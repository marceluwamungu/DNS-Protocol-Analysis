
import dns.resolver
import time
import csv

# Domains we want to investigate
domains = [
    "example.com",
    "wikipedia.org",
    "google.com"
]

# Number of experiments
number_of_tests = 10

# Store all measurements
results = []

print("DNS CACHING EXPERIMENT")
print("======================")

for domain in domains:

    print(f"\nTesting domain: {domain}")

    for test_number in range(1, number_of_tests + 1):

        # Create a new resolver with an empty cache
        resolver = dns.resolver.Resolver()
        resolver.cache = dns.resolver.Cache()

        try:
            # FIRST LOOKUP: Cold cache
            start_time = time.perf_counter()

            resolver.resolve(domain, "A")

            cold_time = (time.perf_counter() - start_time) * 1000

            # SECOND LOOKUP: Warm cache
            start_time = time.perf_counter()

            resolver.resolve(domain, "A")

            warm_time = (time.perf_counter() - start_time) * 1000

            print(
                f"Test {test_number}: "
                f"Cold = {cold_time:.3f} ms | "
                f"Warm = {warm_time:.3f} ms"
            )

            results.append([
                domain,
                test_number,
                round(cold_time, 3),
                round(warm_time, 3),
                "Success"
            ])

        except Exception as error:
            print(f"Test {test_number} failed: {error}")

            results.append([
                domain,
                test_number,
                "",
                "",
                "Failed"
            ])

# Save results into a CSV file
with open("dns_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Domain",
        "Test Number",
        "Cold Lookup (ms)",
        "Warm Lookup (ms)",
        "Status"
    ])

    writer.writerows(results)

print("\n======================")
print("EXPERIMENT COMPLETED")
print("Results saved to dns_results.csv")
