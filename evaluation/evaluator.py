import json

from app.candidate import CandidateProfile
from app.data_loader import load_jobs
from app.ranking import rank_jobs
from app.embeddings import SemanticEmbeddingModel
from app.preferences import evaluate_preferences

from evaluation.metrics import (
    ndcg_at_k,
    precision_at_k,
    recall_at_k
)


def evaluate_benchmark(
    benchmark_path: str,
    dataset_path=None,
    k: int = 5,
    skill_weight: float = 0.8,
    preference_weight: float = 0.2,
    semantic_weight: float = 0.0,
    embedding_model=None
) -> dict:

    if (
        isinstance(k, bool)
        or not isinstance(k, int)
        or k <= 0
    ):
        raise ValueError("k must be a positive integer")

    with open(benchmark_path, "r", encoding="utf-8") as file:
        benchmark = json.load(file)

    jobs = (
        load_jobs(dataset_path)
        if dataset_path is not None
        else load_jobs()
    )

    job_ids = {
        job["job_id"]
        for job in jobs
    }

    if semantic_weight > 0 and embedding_model is None:
        embedding_model = SemanticEmbeddingModel()

    candidate_results = []

    for candidate_data in benchmark["candidates"]:

        profile = CandidateProfile(
            **candidate_data["profile"]
        )

        relevance = candidate_data["relevance"]

        for job_id, score in relevance.items():

            if (
                not isinstance(score, int)
                or isinstance(score, bool)
                or score not in range(4)
            ):
                raise ValueError(
                    f"Invalid relevance score for "
                    f"{candidate_data['candidate_id']}, "
                    f"{job_id}: {score}. "
                    f"Expected an integer between 0 and 3."
                )

        # Determine the complete eligible job set using the
        # same hard-constraint rules as the ranking engine.
        eligible_jobs = [
            job
            for job in jobs
            if evaluate_preferences(profile, job)["eligible"]
        ]

        missing_judgments = job_ids - set(relevance)

        if missing_judgments:
            raise ValueError(
                f"Missing relevance judgments for "
                f"{candidate_data['candidate_id']}: "
                f"{sorted(missing_judgments)}"
            )

        unknown_judgments = set(relevance) - job_ids

        if unknown_judgments:
            raise ValueError(
                f"Unknown job IDs in benchmark for "
                f"{candidate_data['candidate_id']}: "
                f"{sorted(unknown_judgments)}"
            )

        ranked_jobs = rank_jobs(
            candidate_skills=None,
            jobs=eligible_jobs,
            candidate_profile=profile,
            skill_weight=skill_weight,
            preference_weight=preference_weight,
            semantic_weight=semantic_weight,
            embedding_model=embedding_model
        )

        # Relevance labels for jobs actually returned by the ranking engine.
        ranked_relevances = [
            relevance[job["job_id"]]
            for job in ranked_jobs
        ]

        # Relevance labels for ALL eligible jobs, including those
        # not returned in the ranked results.
        eligible_relevances = [
            relevance[job["job_id"]]
            for job in eligible_jobs
        ]

        ndcg_score = ndcg_at_k(
            ranked_relevances,
            k,
            ideal_relevances=eligible_relevances
        )

        precision_score = precision_at_k(
            ranked_relevances,
            k
        )

        recall_score = recall_at_k(
            ranked_relevances,
            k,
            ideal_relevances=eligible_relevances
        )

        candidate_results.append({
            "candidate_id": candidate_data["candidate_id"],
            "ndcg": ndcg_score,
            "precision": precision_score,
            "recall": recall_score,
            "ranked_job_ids": [
                job["job_id"]
                for job in ranked_jobs
            ],
            "ranked_relevances": ranked_relevances
        })

    mean_ndcg = (
        sum(result["ndcg"] for result in candidate_results)
        / len(candidate_results)
        if candidate_results
        else 0.0
    )

    mean_precision = (
        sum(result["precision"] for result in candidate_results)
        / len(candidate_results)
        if candidate_results
        else 0.0
    )

    mean_recall = (
        sum(result["recall"] for result in candidate_results)
        / len(candidate_results)
        if candidate_results
        else 0.0
    )

    return {
        "k": k,
        "candidate_count": len(candidate_results),
        "mean_ndcg": round(mean_ndcg, 4),
        "mean_precision": round(mean_precision, 4),
        "mean_recall": round(mean_recall, 4),
        "candidate_results": candidate_results,
        "configuration": {
            "skill_weight": skill_weight,
            "preference_weight": preference_weight,
            "semantic_weight": semantic_weight
        },
    }
