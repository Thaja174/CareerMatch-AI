
from evaluation.evaluator import evaluate_benchmark
from app.embeddings import SemanticEmbeddingModel


PREFERENCE_WEIGHT = 0.20

SEMANTIC_WEIGHTS = [
    0.00,
    0.05,
    0.10,
    0.15,
    0.20,
    0.25,
    0.30,
]


def build_configurations():
    """Build ranking configurations with fixed preference weight."""

    configurations = {}

    for semantic_weight in SEMANTIC_WEIGHTS:

        skill_weight = (
            1.0
            - PREFERENCE_WEIGHT
            - semantic_weight
        )

        name = f"semantic_{semantic_weight:.2f}"

        configurations[name] = {
            "skill_weight": skill_weight,
            "preference_weight": PREFERENCE_WEIGHT,
            "semantic_weight": semantic_weight,
        }

    return configurations


def run_weight_sensitivity(
    benchmark_path,
    dataset_path=None,
    k=5,
):
    """Evaluate ranking quality across semantic weight values."""

    embedding_model = SemanticEmbeddingModel()

    configurations = build_configurations()

    results = {}

    for name, weights in configurations.items():

        print(f"\nEvaluating: {name}")

        print(
            f"Skill={weights['skill_weight']:.2f}, "
            f"Preference={weights['preference_weight']:.2f}, "
            f"Semantic={weights['semantic_weight']:.2f}"
        )

        evaluation = evaluate_benchmark(
            benchmark_path=benchmark_path,
            dataset_path=dataset_path,
            k=k,
            embedding_model=embedding_model,
            **weights
        )

        results[name] = evaluation

    baseline = results["semantic_0.00"]

    print("\n========== WEIGHT SENSITIVITY RESULTS ==========")

    print(
        f"{'Configuration':<18}"
        f"{'Skill':<10}"
        f"{'Semantic':<10}"
        f"{'NDCG@K':<12}"
        f"{'Precision@K':<15}"
        f"{'Recall@K':<12}"
        f"{'Delta':<10}"
    )

    for name, result in results.items():

        weights = configurations[name]

        ndcg_delta = (
            result["mean_ndcg"]
            - baseline["mean_ndcg"]
        )

        print(
            f"{name:<18}"
            f"{weights['skill_weight']:<10.2f}"
            f"{weights['semantic_weight']:<10.2f}"
            f"{result['mean_ndcg']:<12.4f}"
            f"{result['mean_precision']:<15.4f}"
            f"{result['mean_recall']:<12.4f}"
            f"{ndcg_delta:+.4f}"
        )

    best_name = max(
        results,
        key=lambda name: results[name]["mean_ndcg"]
    )

    best_result = results[best_name]
    best_weights = configurations[best_name]

    print("\n========== BEST OBSERVED CONFIGURATION ==========")

    print(f"Configuration: {best_name}")

    print(f"Skill weight: {best_weights['skill_weight']:.2f}")
    print(f"Preference weight: {best_weights['preference_weight']:.2f}")
    print(f"Semantic weight: {best_weights['semantic_weight']:.2f}")

    print(f"NDCG@{k}: {best_result['mean_ndcg']:.4f}")
    print(f"Precision@{k}: {best_result['mean_precision']:.4f}")
    print(f"Recall@{k}: {best_result['mean_recall']:.4f}")

    print(
        f"NDCG improvement over baseline: "
        f"{best_result['mean_ndcg'] - baseline['mean_ndcg']:+.4f}"
    )

    return results


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description="Test semantic weight sensitivity in CareerMatch AI"
    )

    parser.add_argument(
        "--benchmark",
        required=True,
        help="Path to relevance benchmark JSON"
    )

    parser.add_argument(
        "--dataset",
        default=None,
        help="Optional path to jobs dataset JSON"
    )

    parser.add_argument(
        "--k",
        type=int,
        default=5,
        help="Top-K evaluation cutoff"
    )

    args = parser.parse_args()

    run_weight_sensitivity(
        benchmark_path=args.benchmark,
        dataset_path=args.dataset,
        k=args.k,
    )
