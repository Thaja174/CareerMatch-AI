# Cross-Benchmark Ranking Evaluation

## Purpose

Compare skill-based baseline ranking and hybrid ranking across three synthetic benchmarks to assess whether the hybrid approach generalizes beyond the development benchmark.

## Benchmark Results

| Benchmark | Configuration | NDCG@5 | Precision@5 | Recall@5 |
|---|---|---:|---:|---:|
| V3 Development | skill_baseline | 0.9470 | 0.9000 | 0.7312 |
| V3 Development | hybrid | 0.9512 | 0.9000 | 0.7312 |
| V3 Development | hybrid_semantic_005 | 0.9531 | 0.9000 | 0.7312 |
| V3 Development | semantic_only | 0.9208 | 0.8000 | 0.6521 |
| Holdout V1 | skill_baseline | 0.9645 | 0.7500 | 0.8361 |
| Holdout V1 | hybrid | 0.9773 | 0.7750 | 0.8674 |
| Holdout V1 | hybrid_semantic_005 | 0.9773 | 0.7750 | 0.8674 |
| Holdout V1 | semantic_only | 0.9556 | 0.7250 | 0.8194 |
| V4 Unseen Jobs | skill_baseline | 0.9463 | 0.6250 | 0.8292 |
| V4 Unseen Jobs | hybrid | 0.9694 | 0.6750 | 0.9021 |
| V4 Unseen Jobs | hybrid_semantic_005 | 0.9694 | 0.6750 | 0.9021 |
| V4 Unseen Jobs | semantic_only | 0.9256 | 0.6500 | 0.8563 |

## Hybrid Improvement Over Skill Baseline

| Benchmark | NDCG Improvement | Precision Improvement | Recall Improvement |
|---|---:|---:|---:|
| V3 Development | +0.0042 | 0.0000 | 0.0000 |
| Holdout V1 | +0.0128 | +0.0250 | +0.0313 |
| V4 Unseen Jobs | +0.0231 | +0.0500 | +0.0729 |

## Observations

- Hybrid ranking improved NDCG across all three benchmarks.
- Holdout V1 and V4 showed improvements in both Precision@5 and Recall@5.
- Semantic-only ranking performed worse than the skill-based baseline in NDCG across all benchmarks.
- The small-semantic hybrid configuration performed best on V3 development NDCG and matched hybrid aggregate metrics on both holdout benchmarks.
- On V4, hybrid improved 5 candidates, left 3 unchanged, and degraded none.

## Limitations

- Benchmarks use synthetic job data and rubric-based relevance labels.
- Results do not establish performance on real job postings or real users.
- The benchmarks are finite and may not represent all candidate profiles or job markets.
- Ranking weights should be revisited after integration testing and evaluation with more realistic data.

## Provisional Ranking Configuration

Use hybrid_semantic_005 as the provisional configuration:

- Skill weight: 0.75
- Preference weight: 0.20
- Semantic weight: 0.05

This is a temporary benchmark-based choice, not a universally optimal weighting.

## Current Status

Evaluation and benchmark comparison are implemented.
The ranking configuration is provisionally selected.
Real-world relevance validation and API integration remain planned.
