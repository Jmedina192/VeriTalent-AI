"""
Project: VeriTalent AI
Course: CMSC 495 - Computer Science Capstone
Author: Karen Miller
Role: Integration Lead
Date: December 3, 2026

Description:
Limited backend scalability evaluation for the Unit 8
final release of VeriTalent AI.

Measures backend responsiveness under different levels
of concurrent requests using the local OpenAPI endpoint.

Records request success rates, response times, and
throughput.

No external Gemini API requests are required.

This evaluation measures basic backend responsiveness,
not production scalability or concurrent AI processing.
"""

import csv
import statistics
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier
from urllib.request import urlopen


# ============================================================
# TEST CONFIGURATION
# ============================================================

API_URL = "http://127.0.0.1:8000/openapi.json"

CONCURRENCY_LEVELS = [1, 5, 10, 20]

OUTPUT_DIRECTORY = Path(__file__).resolve().parent

REQUEST_TIMEOUT = 15


# ============================================================
# INDIVIDUAL REQUEST
# ============================================================

def send_request(request_id, barrier):

    barrier.wait()
    start = time.perf_counter()

    try:
        with urlopen(
            API_URL, timeout=REQUEST_TIMEOUT
        ) as response:

            status_code = response.status
            response.read()

        elapsed = time.perf_counter() - start

        return {
            "request_id": request_id,
            "status": (
                "SUCCESS" if status_code == 200 else "FAIL"
            ),
            "http_status": status_code,
            "response_seconds": round(elapsed, 6),
            "error": ""
        }

    except Exception as error:

        elapsed = time.perf_counter() - start

        return {
            "request_id": request_id,
            "status": "FAIL",
            "http_status": getattr(error, "code", ""),
            "response_seconds": round(elapsed, 6),
            "error": str(error)
        }


# ============================================================
# CONCURRENT REQUEST EVALUATION
# ============================================================

def main():

    all_results = []

    total_requests = 0
    total_successful = 0

    print("=" * 65)
    print("VERITALENT AI - LIMITED SCALABILITY EVALUATION")
    print("=" * 65)

    # Warm up the endpoint before collecting measurements.

    with urlopen(
        API_URL, timeout=REQUEST_TIMEOUT
    ) as response:
        response.read()

    print("Backend warm-up completed successfully.")

    for concurrency in CONCURRENCY_LEVELS:

        barrier = Barrier(concurrency)

        start = time.perf_counter()

        with ThreadPoolExecutor(
            max_workers=concurrency
        ) as executor:

            futures = [
                executor.submit(
                    send_request, request_id, barrier
                )
                for request_id in range(1, concurrency + 1)
            ]

            results = [
                future.result() for future in futures
            ]

        batch_time = time.perf_counter() - start

        successful = [
            result for result in results
            if result["status"] == "SUCCESS"
        ]

        failed = len(results) - len(successful)

        response_times = [
            result["response_seconds"]
            for result in successful
        ]

        success_rate = (
            len(successful) / len(results) * 100
        )

        throughput = len(successful) / batch_time

        total_requests += len(results)
        total_successful += len(successful)

        print("\n" + "-" * 65)
        print(f"Concurrency level: {concurrency}")
        print(f"Total requests: {len(results)}")
        print(f"Successful requests: {len(successful)}")
        print(f"Failed requests: {failed}")
        print(f"Success rate: {success_rate:.2f}%")

        if response_times:

            print(
                f"Mean response time: "
                f"{statistics.mean(response_times):.6f} seconds"
            )

            print(
                f"Median response time: "
                f"{statistics.median(response_times):.6f} seconds"
            )

            print(
                f"Minimum response time: "
                f"{min(response_times):.6f} seconds"
            )

            print(
                f"Maximum response time: "
                f"{max(response_times):.6f} seconds"
            )

        print(f"Batch duration: {batch_time:.6f} seconds")
        print(f"Throughput: {throughput:.2f} requests/second")

        for result in results:

            result["concurrency_level"] = concurrency

            all_results.append(result)


    # ========================================================
    # FINAL SUMMARY
    # ========================================================

    print("\n" + "=" * 65)
    print("FINAL SCALABILITY EVALUATION RESULTS")
    print("=" * 65)

    print(f"Concurrency levels tested: {len(CONCURRENCY_LEVELS)}")
    print(f"Total requests: {total_requests}")
    print(f"Successful requests: {total_successful}")
    print(f"Failed requests: {total_requests - total_successful}")

    print(
        f"Overall success rate: "
        f"{total_successful / total_requests * 100:.2f}%"
    )

    print("\nImportant:")
    print("This test measures local backend responsiveness.")
    print("Concurrent Gemini AI processing was not tested.")
    print("Production scalability cannot be established.")


    # ========================================================
    # EXPORT TESTING EVIDENCE
    # ========================================================

    output_file = (
        OUTPUT_DIRECTORY / "scalability_evaluation_results.csv"
    )

    fields = [
        "concurrency_level",
        "request_id",
        "status",
        "http_status",
        "response_seconds",
        "error"
    ]

    with open(
        output_file, "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(all_results)

    print(f"\nResults saved to: {output_file}")
    print("=" * 65)


if __name__ == "__main__":
    main()