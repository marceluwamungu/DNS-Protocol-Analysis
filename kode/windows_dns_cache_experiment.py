
import socket
import time
import csv
import subprocess

domains = [
    "example.com",
    "wikipedia.org",
    "google.com"
]

number_of_tests = 10
results = []

print("WINDOWS DNS CACHE EXPERIMENT")
print("============================")

for domain in domains:

    print(f"\nTesting domain: {domain}")

    for test_number in range(1, number_of_tests + 1):

        try:
            # Clear the Windows DNS cache
            flush = subprocess.run(
                ["ipconfig", "/flushdns"],
                capture_output=True,
                text=True
            )

            if flush.returncode != 0:
                raise RuntimeError("Could not clear Windows DNS cache")

            # FIRST LOOKUP: Windows cache is cleared
            start_time = time.perf_counter()

            cold_result = socket.getaddrinfo(
                domain,
                None,
                family=socket.AF_INET,
                type=socket.SOCK_STREAM
            )

            cold_time = (time.perf_counter() - start_time) * 1000

            # SECOND LOOKUP: Windows may now have the answer cached
            start_time = time.perf_counter()

            warm_result = socket.getaddrinfo(
                domain,
                None,
                family=socket.AF_INET,
                type=socket.SOCK_STREAM
            )

            warm_time = (time.perf_counter() - start_time) * 1000

            ip_address = cold_result[0][4][0]

            reduction = (
                (cold_time - warm_time) / cold_time
            ) * 100 if cold_time > 0 else 0

            print(
                f"Test {test_number}: "
                f"Cold = {cold_time:.3f} ms | "
                f"Warm = {warm_time:.3f} ms"
            )

            results.append([
                domain,
                test_number,
                ip_address,
                round(cold_time, 3),
                round(warm_time, 3),
                round(reduction, 2),
                "Success"
            ])

        except Exception as error:
            print(f"Test {test_number} failed: {error}")

            results.append([
                domain,
                test_number,
                "",
                "",
                "",
                "",
                str(error)
            ])

# Save experimental measurements
with open("windows_dns_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Domain",
        "Test Number",
        "IPv4 Address",
        "Cold Lookup (ms)",
        "Warm Lookup (ms)",
        "Reduction (%)",
        "Status"
    ])

    writer.writerows(results)

print("\n============================")
print("WINDOWS DNS EXPERIMENT FINISHED")
print("Results saved to windows_dns_results.csv")


import statistics

print("\nFINAL EXPERIMENT SUMMARY")
print("=========================")

for domain in domains:

    successful = [
        row for row in results
        if row[0] == domain and row[6] == "Success"
    ]

    cold_times = [float(row[3]) for row in successful]
    warm_times = [float(row[4]) for row in successful]

    if cold_times and warm_times:

        cold_average = statistics.mean(cold_times)
        warm_average = statistics.mean(warm_times)

        reduction = (
            (cold_average - warm_average)
            / cold_average
        ) * 100

        print("\nDomain:", domain)
        print("Cold average:", round(cold_average, 3), "ms")
        print("Warm average:", round(warm_average, 3), "ms")
        print("Reduction:", round(reduction, 2), "%")

