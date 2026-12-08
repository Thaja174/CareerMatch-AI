# CareerMatch AI — Ranking Evaluation

## 1. Purpose

This module evaluates CareerMatch AI job-ranking quality using candidate profiles,
job descriptions, and manually assigned relevance judgments.

The goal is to compare skill-based ranking against personalized hybrid ranking
and measure whether semantic similarity improves recommendation quality.

## 2. Evaluation Pipeline

The evaluation process:

1. Load candidate profiles and relevance judgments from a benchmark JSON file.
2. Load jobs from the job dataset.
3. Generate a ranked list for each candidate using the selected configuration.
4. Compare the ranking against the manually assigned relevance judgments.
5. Calculate ranking metrics at K.
6. Compare configurations and inspect candidate-level ranking changes.

Implementation:
- `evaluation/evaluator.py`
- `evaluation/compare_rankings.py`
- `evaluation/score_diagnostics.py`

## 3. Datasets

### Job Dataset V3

File: `data/jobs_v3.json`

Contains 20 synthetic internship and junior-level job descriptions
across AI, backend, frontend, analytics, DevOps, QA, cloud, and related roles.

This dataset is useful for controlled testing but does not represent a
production job-posting corpus.

### Development Benchmark V3

File: `evaluation/benchmark_v3.json`

Contains 8 candidate profiles and 160 relevance judgments.

This benchmark was used during ranking weight experimentation.
Because it was involved in tuning, its results should be treated as
development results rather than independent validation.

### Candidate Holdout V1

File: `evaluation/benchmark_holdout_v1.json`

Contains 8 additional candidate profiles and 160 relevance judgments
against the same 20 jobs.

This benchmark tests ranking behavior on profiles not used in the original
development benchmark.

It is a candidate-profile holdout, not a fully independent job-dataset holdout.

Relevance labels are manually authored draft judgments and should be
reviewed for consistency before drawing strong conclusions.

## 4. Relevance Scale

| Score | Meaning |
|---|---|
| 3 | Strong fit |
| 2 | Good fit |
| 1 | Weak or transferable fit |
| 0 | Not relevant or violates a hard constraint |

## 5. Ranking Configurations

| Configuration | Skill Weight | Preference Weight | Semantic Weight |
|---|---:|---:|---:|
| Skill Baseline | 0.80 | 0.20 | 0.00 |
| Hybrid | 0.60 | 0.20 | 0.20 |
| Hybrid Semantic 0.05 | 0.75 | 0.20 | 0.05 |
| Semantic Only | 0.00 | 0.00 | 1.00 |

The weights represent the contribution of skill matching, candidate preferences,
and semantic similarity to the ranking score.

The semantic-only configuration is an experimental comparison and does not
represent the recommended production ranking strategy.

## 6. Metrics

### NDCG@5

Measures ranking quality while accounting for relevance grades and the positions
of relevant jobs. Higher values indicate better ordering of relevant results.

### Precision@5

Measures the fraction of the top five recommendations that are relevant
according to the benchmark's relevance threshold.

### Recall@5

Measures the fraction of all relevant jobs retrieved in the top five results.

These metrics evaluate different aspects of recommendation quality and should
be interpreted together.

## 7. Candidate Holdout V1 Results

| Configuration | NDCG@5 | Precision@5 | Recall@5 |
|---|---:|---:|---:|
| Skill Baseline | 0.9465 | 0.7500 | 0.7944 |
| Hybrid | 0.9593 | 0.7750 | 0.8257 |
| Hybrid Semantic 0.05 | 0.9593 | 0.7750 | 0.8257 |
| Semantic Only | 0.9376 | 0.7250 | 0.7778 |

### Baseline vs Hybrid

The hybrid configuration improved all three aggregate metrics:

- NDCG@5: +0.0128
- Precision@5: +0.0250
- Recall@5: +0.0313

Candidate-level diagnostics for the baseline versus the 20% semantic hybrid:

- 3 candidates improved
- 5 candidates unchanged
- 0 candidates degraded
- 1 relevant job promoted into the Top-5
- 1 relevant job demoted out of the Top-5

The aggregate results suggest that combining skill matching, preferences,
and semantic similarity performs better than the skill baseline on this benchmark.

The 5% and 20% semantic configurations produced identical aggregate metrics
on Holdout V1. This does not necessarily mean their individual rankings are
identical.

## 8. Interpretation and Limitations

These results are encouraging but do not establish real-world generalization.

Current limitations:

1. The job dataset contains synthetic job descriptions.
2. Holdout V1 introduces new candidate profiles but reuses the same jobs.
3. Relevance labels are manually authored and have not been independently validated.
4. Weight experimentation on Benchmark V3 may overfit that benchmark.
5. Aggregate metrics can hide candidate-specific ranking changes.
6. No evaluation on live job postings or real user feedback has been performed.

The current evaluation demonstrates controlled ranking behavior, not
production-level recommendation quality.

## 9. Next Validation Steps

1. Review and validate relevance judgments for consistency.
2. Build a new evaluation dataset with previously unseen job descriptions.
3. Include candidate profiles with varied skills, roles, experience, and preferences.
4. Keep the new benchmark separate from weight tuning.
5. Evaluate the current ranking configuration without changing weights.
6. Inspect both aggregate metrics and candidate-level failures.
7. Record future results and regressions.

## 10. Current Status

Implemented:
- Candidate profile and job ranking evaluation
- Relevance judgment validation
- NDCG@K, Precision@K, and Recall@K
- Configuration comparison
- Candidate-level ranking diagnostics
- Development benchmark and candidate holdout benchmark

Evaluated:
- Skill baseline
- Hybrid ranking with semantic similarity
- Lower semantic-weight configuration
- Semantic-only comparison

Not yet established:
- Performance on real job postings
- Independent expert-validated relevance judgments
- Generalization to unseen job descriptions
- Real-user recommendation satisfaction
