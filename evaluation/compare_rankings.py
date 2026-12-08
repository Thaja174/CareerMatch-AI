
from evaluation.evaluator import evaluate_benchmark
from app.embeddings import SemanticEmbeddingModel


CONFIGURATIONS = {
    "skill_baseline": {
        "skill_weight": 0.8,
        "preference_weight": 0.2,
        "semantic_weight": 0.0
    },
    "hybrid": {
        "skill_weight": 0.6,
        "preference_weight": 0.2,
        "semantic_weight": 0.2
    },
    "hybrid_semantic_005": {
        "skill_weight": 0.75,
        "preference_weight": 0.20,
        "semantic_weight": 0.05
    },
    "semantic_only": {
        "skill_weight": 0.0,
        "preference_weight": 0.0,
        "semantic_weight": 1.0
    }
}

def get_candidate_map(evaluation_result):
    """Return candidate results indexed by candidate ID."""
    return {
        candidate["candidate_id"]: candidate
        for candidate in evaluation_result["candidate_results"]
    }

def get_job_ranks(candidate_result):
    """Return each job's 1-based rank."""
    return {
        job_id: rank
        for rank, job_id in enumerate(
            candidate_result["ranked_job_ids"],
            start=1
        )
    }


def analyze_candidate_improvements(
    baseline_result,
    hybrid_result,
    k=5
):
    """Compare hybrid ranking against skill baseline."""

    baseline_candidates = get_candidate_map(baseline_result)
    hybrid_candidates = get_candidate_map(hybrid_result)

    if baseline_candidates.keys() != hybrid_candidates.keys():
        raise ValueError(
            "Baseline and hybrid results contain different candidates"
        )

    summary = {
        "improved": 0,
        "unchanged": 0,
        "degraded": 0,
        "baseline_top_k_relevant": 0,
        "hybrid_top_k_relevant": 0,
        "promoted_into_top_k": 0,
        "demoted_out_of_top_k": 0,
        "highly_relevant_rank_drops": 0,
    }

    candidate_diagnostics = []

    for candidate_id, baseline in baseline_candidates.items():
        hybrid = hybrid_candidates[candidate_id]

        ndcg_delta = hybrid["ndcg"] - baseline["ndcg"]

        if ndcg_delta > 1e-9:
            summary["improved"] += 1
            status = "improved"
        elif ndcg_delta < -1e-9:
            summary["degraded"] += 1
            status = "degraded"
        else:
            summary["unchanged"] += 1
            status = "unchanged"

        baseline_ranks = get_job_ranks(baseline)
        hybrid_ranks = get_job_ranks(hybrid)

        baseline_top_k = sum(
            relevance > 0
            for relevance in baseline["ranked_relevances"][:k]
        )

        hybrid_top_k = sum(
            relevance > 0
            for relevance in hybrid["ranked_relevances"][:k]
        )

        summary["baseline_top_k_relevant"] += baseline_top_k
        summary["hybrid_top_k_relevant"] += hybrid_top_k

        relevant_jobs = []
        promoted_jobs = []
        demoted_jobs = []
        highly_relevant_drops = []

        for job_id, relevance in zip(
            baseline["ranked_job_ids"],
            baseline["ranked_relevances"]
        ):
            if relevance <= 0:
                continue

            baseline_rank = baseline_ranks[job_id]
            hybrid_rank = hybrid_ranks[job_id]

            rank_change = baseline_rank - hybrid_rank

            job_diagnostic = {
                "job_id": job_id,
                "relevance": relevance,
                "baseline_rank": baseline_rank,
                "hybrid_rank": hybrid_rank,
                "rank_change": rank_change,
            }

            relevant_jobs.append(job_diagnostic)

            # A relevant job enters Top-K in the hybrid ranking.
            if baseline_rank > k and hybrid_rank <= k:
                promoted_jobs.append(job_diagnostic)
                summary["promoted_into_top_k"] += 1

            # A relevant job leaves Top-K in the hybrid ranking.
            if baseline_rank <= k and hybrid_rank > k:
                demoted_jobs.append(job_diagnostic)
                summary["demoted_out_of_top_k"] += 1

            # Relevance 2 or 3 is considered highly relevant.
            if relevance >= 2 and hybrid_rank > baseline_rank:
                highly_relevant_drops.append(job_diagnostic)
                summary["highly_relevant_rank_drops"] += 1

        candidate_diagnostics.append({
            "candidate_id": candidate_id,
            "baseline_ndcg": baseline["ndcg"],
            "hybrid_ndcg": hybrid["ndcg"],
            "ndcg_delta": ndcg_delta,
            "status": status,
            "baseline_top_k_relevant": baseline_top_k,
            "hybrid_top_k_relevant": hybrid_top_k,
            "relevant_jobs": relevant_jobs,
            "promoted_jobs": promoted_jobs,
            "demoted_jobs": demoted_jobs,
            "highly_relevant_drops": highly_relevant_drops,
        })

    return summary, candidate_diagnostics



def print_improvement_analysis(summary, diagnostics, k=5):
    """Print candidate-level hybrid ranking diagnostics."""

    print("\n========== CANDIDATE IMPROVEMENT ANALYSIS ==========")

    print(f"Candidates improved : {summary['improved']}")
    print(f"Candidates unchanged: {summary['unchanged']}")
    print(f"Candidates degraded : {summary['degraded']}")

    print(f"\nRelevant jobs in Top-{k}:")
    print(
        f"Skill baseline: "
        f"{summary['baseline_top_k_relevant']}"
    )
    print(
        f"Hybrid ranking: "
        f"{summary['hybrid_top_k_relevant']}"
    )

    print(f"\nRelevant jobs promoted into Top-{k}: "
          f"{summary['promoted_into_top_k']}")

    print(f"Relevant jobs demoted out of Top-{k}: "
          f"{summary['demoted_out_of_top_k']}")

    print(
        "Highly relevant jobs (relevance >= 2) "
        "that dropped in rank: "
        f"{summary['highly_relevant_rank_drops']}"
    )

    print("\n========== PER-CANDIDATE DETAILS ==========")

    for candidate in diagnostics:
        print(f"\nCandidate: {candidate['candidate_id']}")

        print(
            f"NDCG: {candidate['baseline_ndcg']:.4f} -> "
            f"{candidate['hybrid_ndcg']:.4f} "
            f"(delta: {candidate['ndcg_delta']:+.4f})"
        )

        print(f"Status: {candidate['status']}")

        print(
            f"Relevant jobs in Top-{k}: "
            f"{candidate['baseline_top_k_relevant']} -> "
            f"{candidate['hybrid_top_k_relevant']}"
        )

        print("\nRelevant job rank changes:")

        for job in candidate["relevant_jobs"]:
            print(
                f"  {job['job_id']} "
                f"(relevance={job['relevance']}): "
                f"{job['baseline_rank']} -> "
                f"{job['hybrid_rank']} "
                f"({job['rank_change']:+d})"
            )

        print(f"\nJobs promoted into Top-{k}:")

        if not candidate["promoted_jobs"]:
            print("  None")
        else:
            for job in candidate["promoted_jobs"]:
                print(
                    f"  {job['job_id']} "
                    f"(relevance={job['relevance']}): "
                    f"{job['baseline_rank']} -> "
                    f"{job['hybrid_rank']}"
                )

        print(f"\nJobs demoted out of Top-{k}:")

        if not candidate["demoted_jobs"]:
            print("  None")
        else:
            for job in candidate["demoted_jobs"]:
                print(
                    f"  {job['job_id']} "
                    f"(relevance={job['relevance']}): "
                    f"{job['baseline_rank']} -> "
                    f"{job['hybrid_rank']}"
                )

        print("\nHighly relevant jobs that dropped:")

        if not candidate["highly_relevant_drops"]:
            print("  None")
        else:
            for job in candidate["highly_relevant_drops"]:
                print(
                    f"  {job['job_id']} "
                    f"(relevance={job['relevance']}): "
                    f"{job['baseline_rank']} -> "
                    f"{job['hybrid_rank']} "
                    f"({job['rank_change']:+d})"
                )


def compare_rankings(
    benchmark_path,
    dataset_path=None,
    k=5
):
    embedding_model = SemanticEmbeddingModel()

    results = {}

    for name, weights in CONFIGURATIONS.items():

        print(f"\nEvaluating: {name}")

        evaluation = evaluate_benchmark(
            benchmark_path=benchmark_path,
            dataset_path=dataset_path,
            k=k,
            embedding_model=embedding_model,
            **weights
        )

        results[name] = evaluation

    baseline = results["skill_baseline"]


    print("\n========== RANKING COMPARISON ==========")

    print(
        f"{'Configuration':<20}"
        f"{'NDCG@K':<12}"
        f"{'Precision@K':<15}"
        f"{'Recall@K':<12}"
    )

    for name, result in results.items():

        print(
            f"{name:<20}"
            f"{result['mean_ndcg']:<12}"
            f"{result['mean_precision']:<15}"
            f"{result['mean_recall']:<12}"
        )

    print("\n========== NDCG IMPROVEMENT ==========")

    for name, result in results.items():

        improvement = (
            result["mean_ndcg"]
            - baseline["mean_ndcg"]
        )

        print(
            f"{name}: {improvement:+.4f}"
        )


    candidate_results_by_config = {
        name: {
            item["candidate_id"]: item
            for item in result["candidate_results"]
        }
        for name, result in results.items()
    }

    baseline_candidates = candidate_results_by_config[
        "skill_baseline"
    ]

    expected_candidate_ids = set(baseline_candidates)

    for name, candidates in candidate_results_by_config.items():

        if set(candidates) != expected_candidate_ids:
            raise ValueError(
                f"Candidate mismatch in configuration: {name}"
            )
    baseline_result = results["skill_baseline"]
    hybrid_result = results["hybrid"]

    summary, diagnostics = analyze_candidate_improvements(
        baseline_result,
        hybrid_result,
        k=k
    )

    print_improvement_analysis(
        summary,
        diagnostics,
        k=k
    )
    print("\n========== PER-CANDIDATE RANKINGS ==========")

    for candidate_id in baseline_candidates:

        print(f"\nCandidate: {candidate_id}")

        for name, candidates in candidate_results_by_config.items():

            candidate_result = candidates[candidate_id]

            print(f"\n{name}:")

            for job_id, relevance in zip(
                candidate_result["ranked_job_ids"],
                candidate_result["ranked_relevances"]
            ):
                print(f"  {job_id} | Relevance: {relevance}")

            print(
                f"  NDCG: {candidate_result['ndcg']:.4f}"
            )

    return results


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Compare CareerMatch AI ranking strategies"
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
        default=5
    )

    args = parser.parse_args()

    compare_rankings(
        benchmark_path=args.benchmark,
        dataset_path=args.dataset,
        k=args.k
    )

