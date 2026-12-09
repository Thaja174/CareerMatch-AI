# CareerMatch AI — Ranking Evaluation

## 1. Purpose

This module evaluates CareerMatch AI job-ranking quality using candidate profiles, job descriptions, and manually assigned relevance judgments.

The goal is to compare skill-based ranking against personalized hybrid ranking and measure whether semantic similarity improves recommendation quality.

The evaluation also checks whether ranking improvements remain consistent across different candidate profiles and job datasets.

## 2. Evaluation Pipeline

The evaluation process:

1. Load candidate profiles and relevance judgments from a benchmark JSON file.
2. Load jobs from the selected job dataset.
3. Apply candidate hard constraints, such as required work mode and location.
4. Generate a ranked list of eligible jobs using the selected ranking configuration.
5. Compare the ranking against manually assigned relevance judgments.
6. Calculate ranking metrics at K.
7. Compare configurations and inspect candidate-level ranking changes.

Implementation:
- `evaluation/evaluator.py`
- `evaluation/compare_rankings.py`
- `evaluation/score_diagnostics.py`
- `evaluation/metrics.py`

### Eligibility-Aware Evaluation

The evaluator distinguishes between:

- **Ineligible jobs:** Jobs that violate candidate hard constraints, such as a required remote work mode.
- **Eligible jobs:** Jobs that satisfy hard constraints and can be considered for recommendation.

NDCG and Recall use the relevance judgments of eligible jobs when constructing the ideal ranking and relevant-job denominator.

Precision measures relevance within the returned Top-K recommendations.

This prevents jobs that cannot be recommended due to hard constraints from distorting ranking-quality measurements.

A job can still have a high intrinsic relevance judgment while being ineligible for a particular candidate.

## 3. Datasets

### Job Dataset V3

File: `data/jobs_v3.json`

Contains 20 synthetic internship and junior-level job descriptions across AI, backend, frontend, analytics, DevOps, QA, cloud, and related roles.

This dataset is useful for controlled testing but does not represent a production job-posting corpus.

### Development Benchmark V3

File: `evaluation/benchmark_v3.json`

Contains 8 candidate profiles and 160 relevance judgments.

This benchmark was used during ranking weight experimentation.

Because it was involved in tuning, its results should be treated as development results rather than independent validation.

### Candidate Holdout V1

File: `evaluation/benchmark_holdout_v1.json`

Contains 8 additional candidate profiles and 160 relevance judgments against the same 20 jobs.

This benchmark tests ranking behavior on profiles not used in the original development benchmark.

It is a candidate-profile holdout, not a fully independent job-dataset holdout.

Relevance labels are manually authored draft judgments and should be reviewed for consistency before drawing strong conclusions.

### Job Holdout V4

Files:
- `data/jobs_v4.json`
- `evaluation/benchmark_v4.json`

Contains 20 newly authored synthetic job descriptions and 8 candidate profiles with 160 relevance judgments.

V4 introduces job descriptions not used in the V3 development or Holdout V1 evaluations.

It provides an additional controlled evaluation of ranking behavior against unseen synthetic jobs.

The relevance judgments are rubric-based synthetic benchmark labels, not real user feedback or independently validated expert judgments.

## 4. Relevance Scale

| Score | Meaning |
|---|---|
| 3 | Strong fit |
| 2 | Good fit |
| 1 | Weak or transferable fit |
| 0 | Not relevant |

Hard eligibility is evaluated separately from relevance judgments.

A job can have a positive intrinsic relevance label but still be excluded from recommendation if it violates a candidate's hard constraints.

## 5. Ranking Configurations

| Configuration | Skill Weight | Preference Weight | Semantic Weight |
|---|---:|---:|---:|
| Skill Baseline | 0.80 | 0.20 | 0.00 |
| Hybrid | 0.60 | 0.20 | 0.20 |
| Hybrid Semantic 0.05 | 0.75 | 0.20 | 0.05 |
| Semantic Only | 0.00 | 0.00 | 1.00 |

The weights represent the contribution of skill matching, candidate preferences, and semantic similarity to the ranking score.

The semantic-only configuration is an experimental comparison and does not represent the recommended production ranking strategy.

### Provisional Ranking Configuration

Based on current benchmark results, the lower-semantic-weight configuration is provisionally preferred:

- Skill weight: 0.75
- Preference weight: 0.20
- Semantic weight: 0.05

This configuration achieved the best NDCG@5 on V3 development and matched the 20% semantic hybrid's aggregate metrics on Holdout V1 and V4.

This is a temporary benchmark-based choice, not a universally optimal configuration. It should be re-evaluated after integration testing and validation using more realistic job data.

## 6. Metrics

### NDCG@5

Measures ranking quality while accounting for relevance grades and the positions of relevant jobs. Higher values indicate better ordering of relevant results.

### Precision@5

Measures the fraction of the top five recommendations that are relevant according to the benchmark's relevance threshold.

### Recall@5

Measures the fraction of all eligible relevant jobs retrieved in the top five results.

These metrics evaluate different aspects of recommendation quality and should be interpreted together.

## 7. Development Benchmark V3 Results

| Configuration | NDCG@5 | Precision@5 | Recall@5 |
|---|---:|---:|---:|
| Skill Baseline | 0.9470 | 0.9000 | 0.7312 |
| Hybrid | 0.9512 | 0.9000 | 0.7312 |
| Hybrid Semantic 0.05 | 0.9531 | 0.9000 | 0.7312 |
| Semantic Only | 0.9208 | 0.8000 | 0.6521 |

### Baseline vs Hybrid

Hybrid ranking improved NDCG@5 by 0.0042 while Precision@5 and Recall@5 remained unchanged.

Candidate-level diagnostics for the baseline versus the 20% semantic hybrid:

- 2 candidates improved
- 6 candidates unchanged
- 0 candidates degraded

The 5% semantic configuration achieved a further NDCG@5 improvement of 0.0061 over the skill baseline.

## 8. Candidate Holdout V1 Results

Results below use the eligibility-aware evaluator.

| Configuration | NDCG@5 | Precision@5 | Recall@5 |
|---|---:|---:|---:|
| Skill Baseline | 0.9645 | 0.7500 | 0.8361 |
| Hybrid | 0.9773 | 0.7750 | 0.8674 |
| Hybrid Semantic 0.05 | 0.9773 | 0.7750 | 0.8674 |
| Semantic Only | 0.9556 | 0.7250 | 0.8194 |

### Baseline vs Hybrid

The hybrid configuration improved all three aggregate metrics:

- NDCG@5: +0.0128
- Precision@5: +0.0250
- Recall@5: +0.0313

Candidate-level diagnostics:

- 3 candidates improved
- 5 candidates unchanged
- 0 candidates degraded
- 1 relevant job promoted into the Top-5
- 1 relevant job demoted out of the Top-5

The 5% and 20% semantic configurations produced identical aggregate metrics on Holdout V1. This does not necessarily mean their individual rankings are identical.

## 9. Job Holdout V4 Results

Results below use the eligibility-aware evaluator.

| Configuration | NDCG@5 | Precision@5 | Recall@5 |
|---|---:|---:|---:|
| Skill Baseline | 0.9463 | 0.6250 | 0.8292 |
| Hybrid | 0.9694 | 0.6750 | 0.9021 |
| Hybrid Semantic 0.05 | 0.9694 | 0.6750 | 0.9021 |
| Semantic Only | 0.9256 | 0.6500 | 0.8563 |

### Baseline vs Hybrid

The hybrid configuration improved all three aggregate metrics:

- NDCG@5: +0.0231
- Precision@5: +0.0500
- Recall@5: +0.0729

Candidate-level diagnostics:

- 5 candidates improved
- 3 candidates unchanged
- 0 candidates degraded
- Relevant jobs in Top-5 increased from 37 to 38

The V4 results suggest that the hybrid approach continues to perform better than the skill baseline on a benchmark containing previously unseen synthetic job descriptions.

The 5% and 20% semantic configurations produced identical aggregate metrics on V4. This does not establish that the configurations produce identical rankings or that either weight is universally optimal.

## 10. Cross-Benchmark Comparison

### Hybrid Improvement Over Skill Baseline

| Benchmark | NDCG Improvement | Precision Improvement | Recall Improvement |
|---|---:|---:|---:|
| V3 Development | +0.0042 | 0.0000 | 0.0000 |
| Holdout V1 | +0.0128 | +0.0250 | +0.0313 |
| V4 Unseen Jobs | +0.0231 | +0.0500 | +0.0729 |

### Observations

- Hybrid ranking improved NDCG across all three benchmarks.
- Precision and Recall remained unchanged on V3, while both improved on Holdout V1 and V4.
- Semantic-only ranking performed worse than the skill baseline in NDCG across all three benchmarks.
- The lower-semantic-weight hybrid achieved the best V3 NDCG and matched hybrid aggregate metrics on both holdout benchmarks.
- No candidate degradation was observed in the reported hybrid candidate-level comparisons.
- V4 provides additional evidence that hybrid ranking behavior is not limited to the original development candidate profiles and job dataset.

These findings are encouraging but should be interpreted as promising results on controlled synthetic benchmarks rather than proof of real-world recommendation quality.

## 11. Interpretation and Limitations

Current limitations:

1. The job datasets contain synthetic job descriptions.
2. Relevance labels are manually authored or rubric-based and have not been independently validated.
3. Holdout V1 introduces new candidate profiles but reuses the V3 job dataset.
4. V4 introduces new synthetic job descriptions but does not represent live job-market data.
5. Weight experimentation on Benchmark V3 may overfit that benchmark.
6. Aggregate metrics can hide candidate-specific ranking changes.
7. No evaluation on live job postings or real user feedback has been performed.
8. No production-scale retrieval latency or ranking throughput evaluation has been performed.

The current evaluation demonstrates controlled ranking behavior, not production-level recommendation quality.

## 12. Next Validation Steps

1. Review and validate relevance judgments for consistency.
2. Add more diverse candidate profiles and job descriptions.
3. Keep new evaluation benchmarks separate from weight tuning.
4. Evaluate the provisional ranking configuration without changing weights.
5. Inspect aggregate metrics and candidate-level failures.
6. Add integration tests for the complete recommendation pipeline.
7. Validate ranking explanations against score breakdowns.
8. Evaluate recommendations using more realistic job data and user feedback when available.
9. Record future results and regressions.

## 13. Current Status

Implemented:
- Candidate profile and job ranking evaluation
- Relevance judgment validation
- Eligibility-aware benchmark evaluation
- NDCG@K, Precision@K, and Recall@K
- Configuration comparison
- Candidate-level ranking diagnostics
- Development benchmark V3
- Candidate Holdout V1
- Job Holdout V4

Evaluated:
- Skill baseline
- Hybrid ranking with semantic similarity
- Lower semantic-weight configuration
- Semantic-only comparison
- Three benchmark configurations using eligibility-aware evaluation

Provisionally selected:
- Skill weight: 0.75
- Preference weight: 0.20
- Semantic weight: 0.05

Not yet established:
- Performance on real job postings
- Independent expert-validated relevance judgments
- Generalization to real-world candidate and job populations
- Real-user recommendation satisfaction
- Production-scale retrieval and ranking performance

API integration, user-facing recommendation explanations, and real-world evaluation remain planned.
