
import argparse
import json
from collections import Counter


def main():
    parser = argparse.ArgumentParser(
        description="Audit relevance labels in a job recommendation benchmark."
    )

    parser.add_argument(
        "--benchmark",
        default="evaluation/benchmark_v3.json",
        help="Path to benchmark JSON (defaults to benchmark_v3.json)",
    )

    args = parser.parse_args()

    with open(args.benchmark, "r", encoding="utf-8") as file:
        benchmark = json.load(file)

    all_labels = []
    candidate_stats = []

    for candidate in benchmark["candidates"]:
        relevance = candidate["relevance"]

        labels = list(relevance.values())
        counts = Counter(labels)

        all_labels.extend(labels)

        candidate_stats.append({
            "candidate_id": candidate["candidate_id"],
            "total_jobs": len(labels),
            "high_relevance": counts[3],
            "medium_relevance": counts[2],
            "low_relevance": counts[1],
            "irrelevant": counts[0],
            "relevance_3_ratio": counts[3] / len(labels),
            "relevance_0_ratio": counts[0] / len(labels),
        })

    print("\n========== BENCHMARK AUDIT ==========\n")
    print("Benchmark file:", args.benchmark)
    print("Total candidates:", len(candidate_stats))
    print("Total judgments:", len(all_labels))

    print("\nOverall relevance distribution:")

    counts = Counter(all_labels)

    for score in sorted(counts):
        percentage = counts[score] / len(all_labels) * 100

        print(
            f"Relevance {score}: "
            f"{counts[score]} "
            f"({percentage:.2f}%)"
        )

    print("\nPer-candidate distribution:")

    for stats in candidate_stats:
        print(
            f"{stats['candidate_id']} | "
            f"High: {stats['high_relevance']} | "
            f"Medium: {stats['medium_relevance']} | "
            f"Low: {stats['low_relevance']} | "
            f"Irrelevant: {stats['irrelevant']} | "
            f"High ratio: {stats['relevance_3_ratio']:.2f}"
        )


if __name__ == "__main__":
    main()
