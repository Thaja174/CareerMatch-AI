
import statistics

from app.candidate import CandidateProfile
from app.data_loader import load_jobs
from app.ranking import rank_jobs
from app.embeddings import SemanticEmbeddingModel


def get_distribution(values):
    if not values:
        return {}

    ordered = sorted(values)

    def percentile(p):
        index = round((len(ordered) - 1) * p)
        return ordered[index]

    return {
        "count": len(values),
        "min": min(values),
        "max": max(values),
        "mean": statistics.mean(values),
        "median": statistics.median(values),
        "std_dev": statistics.pstdev(values),
        "p25": percentile(0.25),
        "p75": percentile(0.75),
    }


def print_distribution(name, values):
    result = get_distribution(values)

    if not result:
        print(f"\n{name}: No values")
        return

    print(f"\n{name}")
    print("-" * len(name))

    for key, value in result.items():
        if key == "count":
            print(f"{key:<12}: {value}")
        else:
            print(f"{key:<12}: {value:.4f}")


def pairwise_order_disagreement(baseline, hybrid):
    """
    Measure the fraction of job pairs whose relative order
    differs between baseline and hybrid rankings.
    """

    baseline_ids = [job["job_id"] for job in baseline]
    hybrid_ids = [job["job_id"] for job in hybrid]

    baseline_rank = {
        job_id: index
        for index, job_id in enumerate(baseline_ids)
    }

    hybrid_rank = {
        job_id: index
        for index, job_id in enumerate(hybrid_ids)
    }

    common_ids = set(baseline_rank) & set(hybrid_rank)

    ids = list(common_ids)

    total_pairs = 0
    changed_pairs = 0

    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            job_a = ids[i]
            job_b = ids[j]

            baseline_order = (
                baseline_rank[job_a] < baseline_rank[job_b]
            )

            hybrid_order = (
                hybrid_rank[job_a] < hybrid_rank[job_b]
            )

            total_pairs += 1

            if baseline_order != hybrid_order:
                changed_pairs += 1

    if total_pairs == 0:
        return 0.0

    return changed_pairs / total_pairs



def run_diagnostics(
    benchmark_path,
    dataset_path,
    k=5,
    candidate_ids=None,
):
    import json

    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("k must be a positive integer")

    jobs = load_jobs(dataset_path)

    with open(benchmark_path, "r", encoding="utf-8") as file:
        benchmark = json.load(file)

    candidates = benchmark["candidates"]

    if candidate_ids:
        requested = set(candidate_ids)
        available = {
            candidate["candidate_id"]
            for candidate in candidates
        }

        unknown = requested - available

        if unknown:
            raise ValueError(
                f"Unknown candidate IDs: {sorted(unknown)}"
            )

        candidates = [
            candidate
            for candidate in candidates
            if candidate["candidate_id"] in requested
        ]

    embedding_model = SemanticEmbeddingModel()

    print("\n========== SCORE DIAGNOSTICS ==========")
    print(f"Dataset jobs: {len(jobs)}")
    print(f"Candidates: {len(candidates)}")
    print(f"Top-K: {k}")

    for candidate_data in candidates:
        candidate_id = candidate_data["candidate_id"]

        profile = CandidateProfile(
            **candidate_data["profile"]
        )

        relevance = candidate_data["relevance"]

        baseline = rank_jobs(
            candidate_skills=None,
            jobs=jobs,
            candidate_profile=profile,
            skill_weight=0.8,
            preference_weight=0.2,
            semantic_weight=0.0,
        )

        hybrid = rank_jobs(
            candidate_skills=None,
            jobs=jobs,
            candidate_profile=profile,
            skill_weight=0.6,
            preference_weight=0.2,
            semantic_weight=0.2,
            embedding_model=embedding_model,
        )

        baseline_ranks = {
            job["job_id"]: rank
            for rank, job in enumerate(baseline, start=1)
        }

        hybrid_ranks = {
            job["job_id"]: rank
            for rank, job in enumerate(hybrid, start=1)
        }

        baseline_map = {
            job["job_id"]: job
            for job in baseline
        }

        hybrid_map = {
            job["job_id"]: job
            for job in hybrid
        }

        print(f"\n{'=' * 90}")
        print(f"Candidate: {candidate_id}")
        print(f"Eligible jobs: {len(hybrid)}")

        baseline_top_k = baseline[:k]
        hybrid_top_k = hybrid[:k]

        baseline_top_k_relevant = sum(
            relevance[job["job_id"]] > 0
            for job in baseline_top_k
        )

        hybrid_top_k_relevant = sum(
            relevance[job["job_id"]] > 0
            for job in hybrid_top_k
        )

        print(
            f"Relevant jobs in Top-{k}: "
            f"{baseline_top_k_relevant} -> "
            f"{hybrid_top_k_relevant}"
        )

        disagreement = pairwise_order_disagreement(
            baseline,
            hybrid
        )

        print(
            f"Pairwise ordering disagreement: "
            f"{disagreement:.2%}"
        )

        print("\nJOB SCORE AND RANK COMPARISON")

        print(
            f"{'Job':<8}"
            f"{'Rel':<5}"
            f"{'Base Rank':<11}"
            f"{'Hybrid Rank':<12}"
            f"{'Skill':<9}"
            f"{'Pref':<9}"
            f"{'Semantic':<11}"
            f"{'Base Score':<12}"
            f"{'Hybrid Score':<13}"
            f"{'Rank Δ':<8}"
        )

        for job in hybrid:
            job_id = job["job_id"]

            base_job = baseline_map[job_id]
            hybrid_job = hybrid_map[job_id]

            breakdown = hybrid_job["score_breakdown"]

            base_rank = baseline_ranks[job_id]
            hybrid_rank = hybrid_ranks[job_id]

            rank_delta = base_rank - hybrid_rank

            print(
                f"{job_id:<8}"
                f"{relevance[job_id]:<5}"
                f"{base_rank:<11}"
                f"{hybrid_rank:<12}"
                f"{breakdown['skill_score']:<9.4f}"
                f"{breakdown['preference_score']:<9.4f}"
                f"{breakdown['semantic_score']:<11.4f}"
                f"{base_job['score']:<12.4f}"
                f"{hybrid_job['score']:<13.4f}"
                f"{rank_delta:+d}"
            )

        print("\nTOP-K JOBS PROMOTED INTO HYBRID:")

        promoted = [
            job_id
            for job_id in hybrid_ranks
            if baseline_ranks[job_id] > k
            and hybrid_ranks[job_id] <= k
            and relevance[job_id] > 0
        ]

        print(promoted if promoted else "None")

        print("\nTOP-K RELEVANT JOBS DEMOTED OUT:")

        demoted = [
            job_id
            for job_id in baseline_ranks
            if baseline_ranks[job_id] <= k
            and hybrid_ranks[job_id] > k
            and relevance[job_id] > 0
        ]

        print(demoted if demoted else "None")



if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Diagnose CareerMatch AI ranking scores"
    )

    parser.add_argument(
        "--benchmark",
        required=True,
        help="Path to candidate relevance benchmark JSON"
    )

    parser.add_argument(
        "--dataset",
        required=True,
        help="Path to jobs dataset JSON"
    )

    parser.add_argument(
        "--k",
        type=int,
        default=5,
        help="Top-K cutoff for diagnostics"
    )

    parser.add_argument(
        "--candidates",
        nargs="+",
        default=None,
        help="Candidate IDs to diagnose"
    )

    args = parser.parse_args()

    run_diagnostics(
        benchmark_path=args.benchmark,
        dataset_path=args.dataset,
        k=args.k,
        candidate_ids=args.candidates
    )
