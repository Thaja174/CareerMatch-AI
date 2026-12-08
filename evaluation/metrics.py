
import math


def dcg_at_k(relevances: list[int], k: int) -> float:
    """
    Calculate Discounted Cumulative Gain at position k.

    Higher relevance values contribute more.
    Results appearing later contribute less.
    """

    if k <= 0:
        raise ValueError("k must be positive")

    score = 0.0

    for index, relevance in enumerate(relevances[:k]):
        gain = (2 ** relevance) - 1
        discount = math.log2(index + 2)

        score += gain / discount

    return score


def ndcg_at_k(
    relevances: list[int],
    k: int,
    ideal_relevances: list[int] | None = None
) -> float:
    """
    Calculate Normalized Discounted Cumulative Gain.

    Compares the actual ranking against the ideal ranking.

    ideal_relevances:
        Relevance judgments for all benchmark jobs.
        If omitted, uses relevances for backward compatibility.
    """

    actual_dcg = dcg_at_k(relevances, k)

    if ideal_relevances is None:
        ideal_relevances = relevances

    ideal_relevances = sorted(
        ideal_relevances,
        reverse=True
    )

    ideal_dcg = dcg_at_k(
        ideal_relevances,
        k
    )

    if ideal_dcg == 0:
        return 0.0

    return actual_dcg / ideal_dcg

def precision_at_k(
    relevances: list[int],
    k: int,
    relevance_threshold: int = 2
) -> float:
    if k <= 0:
        raise ValueError("k must be positive")

    top_k = relevances[:k]

    relevant_count = sum(
        relevance >= relevance_threshold
        for relevance in top_k
    )

    return relevant_count / k


def recall_at_k(
    relevances: list[int],
    k: int,
    ideal_relevances: list[int],
    relevance_threshold: int = 2
) -> float:
    if k <= 0:
        raise ValueError("k must be positive")

    total_relevant = sum(
        relevance >= relevance_threshold
        for relevance in ideal_relevances
    )

    if total_relevant == 0:
        return 0.0

    top_k = relevances[:k]

    retrieved_relevant = sum(
        relevance >= relevance_threshold
        for relevance in top_k
    )

    return retrieved_relevant / total_relevant