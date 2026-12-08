
from evaluation.evaluator import evaluate_benchmark
from app.embeddings import SemanticEmbeddingModel


def run_weight_sweep(benchmark_path, dataset_path=None, k=5):

    embedding_model = SemanticEmbeddingModel()

    configurations = []

    # Keep preference weight fixed at 0.2
    for semantic_weight in [
        0.0, 0.1, 0.2, 0.3,
        0.4, 0.5, 0.6, 0.8
    ]:

        configurations.append({
            "skill_weight": 0.8 - semantic_weight,
            "preference_weight": 0.2,
            "semantic_weight": semantic_weight
        })

    # Pure semantic ranking
    configurations.append({
        "skill_weight": 0.0,
        "preference_weight": 0.0,
        "semantic_weight": 1.0
    })

    results = []

    for config in configurations:

        evaluation = evaluate_benchmark(
            benchmark_path=benchmark_path,
            dataset_path=dataset_path,
            k=k,
            embedding_model=embedding_model,
            **config
        )

        results.append({
            **config,
            "ndcg": evaluation["mean_ndcg"],
            "precision": evaluation["mean_precision"],
            "recall": evaluation["mean_recall"]
        })

    print("\n========== WEIGHT SENSITIVITY ==========")

    print(
        f"{'Skill':<10}"
        f"{'Preference':<12}"
        f"{'Semantic':<10}"
        f"{'NDCG':<10}"
        f"{'Precision':<12}"
        f"{'Recall':<10}"
    )

    for result in results:

        print(
            f"{result['skill_weight']:<10.1f}"
            f"{result['preference_weight']:<12.1f}"
            f"{result['semantic_weight']:<10.1f}"
            f"{result['ndcg']:<10.4f}"
            f"{result['precision']:<12.4f}"
            f"{result['recall']:<10.4f}"
        )

    return results


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser(
        description="CareerMatch AI ranking weight sensitivity analysis"
    )

    parser.add_argument(
        "--benchmark",
        required=True
    )

    parser.add_argument(
        "--dataset",
        default=None
    )

    parser.add_argument(
        "--k",
        type=int,
        default=5
    )

    args = parser.parse_args()

    run_weight_sweep(
        benchmark_path=args.benchmark,
        dataset_path=args.dataset,
        k=args.k
    )
