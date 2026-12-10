# CareerMatch AI

### Semantic Job Recommendation & Personalized Ranking Engine

CareerMatch AI is a Python-based job recommendation backend that matches candidate profiles with relevant job listings using structured skill matching, candidate preferences, and semantic similarity.

The project focuses on building a practical, explainable recommendation engine with personalized ranking, relevance evaluation, and a REST API.

## Features

- Candidate profile normalization and validation
- Job dataset loading and validation from JSON
- Required and preferred skill matching
- Candidate preference evaluation for roles, work modes, and locations
- Hard eligibility filters for required work mode and location
- Semantic matching using Sentence Transformers
- Weighted hybrid ranking of job recommendations
- Personalized top-K job recommendations
- Recommendation explanations with matched skills, missing skills, preference matches, and score breakdown
- FastAPI REST API with request validation and interactive documentation
- Automated unit tests
- Ranking evaluation using benchmark datasets and relevance metrics
- Cached embedding model and candidate embedding reuse for improved performance

## Architecture

```text
Candidate Profile
       |
       v
Profile Normalization
       |
       v
Recommendation Pipeline <------ JSON Job Dataset
       |
       v
Eligibility & Preference Evaluation
       |
       v
Skill Matching + Semantic Similarity
       |
       v
Weighted Ranking
       |
       v
Recommendation Explanations
       |
       v
Top-K Job Recommendations
       |
       v
FastAPI Response
```

### Project Structure

```text
CareerMatch-AI/
├── app/
│   ├── candidate.py
│   ├── data_loader.py
│   ├── embeddings.py
│   ├── explanations.py
│   ├── main.py
│   ├── matching.py
│   ├── normalization.py
│   ├── preferences.py
│   ├── ranking.py
│   ├── recommendations.py
│   ├── scoring.py
│   └── semantic_matching.py
├── data/
│   ├── sample_jobs.json
│   ├── jobs_v2.json
│   ├── jobs_v3.json
│   └── jobs_v4.json
├── evaluation/
│   ├── results/
│   ├── benchmark.json
│   ├── benchmark_v2.json
│   ├── benchmark_v3.json
│   ├── benchmark_v4.json
│   ├── benchmark_holdout_v1.json
│   ├── evaluator.py
│   ├── metrics.py
│   └── README.md
├── tests/
├── requirements.txt
└── README.md
```

## Ranking Approach

CareerMatch AI combines structured matching and semantic similarity to rank jobs for a candidate.

The current default personalized ranking weights are:

| Ranking Signal | Weight |
|---|---:|
| Skill match | 75% |
| Candidate preference match | 20% |
| Semantic similarity | 5% |

The ranking score combines these signals:

```text
Final Score =
    0.75 × Skill Match
  + 0.20 × Preference Match
  + 0.05 × Semantic Similarity
```

Required work mode and location preferences can act as eligibility constraints rather than soft ranking signals.

The semantic component uses the `all-MiniLM-L6-v2` Sentence Transformer model to encode candidate and job descriptions into embedding vectors.

The embedding model is cached and candidate embeddings are reused during ranking to reduce unnecessary computation.

## Technology Stack

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn
- Sentence Transformers
- NumPy
- JSON
- unittest
- Git

## Installation

### Prerequisites

- Python 3.11
- Git
- Windows, Linux, or macOS

### Setup on Windows

Clone the repository:

```powershell
git clone https://github.com/Thaja174/CareerMatch-AI
cd CareerMatch-AI
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

The semantic embedding model may be downloaded automatically from Hugging Face during its first use. An internet connection may be required for this initial download.

## Running the API

Start the FastAPI server:

```powershell
python -m uvicorn app.main:app --reload
```

The API runs locally at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Available Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check service health |
| POST | `/recommend` | Generate personalized job recommendations |

### Recommendation Request Example

```json
{
  "skills": [
    "Python",
    "Machine Learning",
    "FastAPI",
    "SQL"
  ],
  "experience_level": "beginner",
  "preferred_roles": [
    "ai engineering"
  ],
  "preferred_work_modes": [
    "remote"
  ],
  "preferred_locations": [
    "India"
  ],
  "required_work_mode": "remote",
  "required_location": null,
  "top_k": 5
}
```

Send the request using PowerShell:

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/recommend" `
  -Method Post `
  -ContentType "application/json" `
  -Body '{
    "skills": ["Python", "Machine Learning", "FastAPI", "SQL"],
    "experience_level": "beginner",
    "preferred_roles": ["ai engineering"],
    "preferred_work_modes": ["remote"],
    "preferred_locations": ["India"],
    "required_work_mode": "remote",
    "required_location": null,
    "top_k": 5
  }'
```

The response contains ranked job recommendations with scoring and explanation information.

## Testing

The project uses Python's built-in `unittest` framework.

Run the complete test suite:

```powershell
python -m unittest discover -s tests
```


### Current Test Status

- 126 automated tests passing
- Candidate profile and job dataset validation tested
- Skill matching and preference evaluation tested
- Semantic matching and embedding behavior tested
- Ranking and recommendation pipeline tested
- API validation and response behavior tested
- End-to-end recommendation API integration tested
- Evaluation metrics and ranking explanations tested

Tests use Python's built-in `unittest` framework.


## Evaluation

The ranking engine has been evaluated against multiple synthetic relevance benchmarks:

- V3 benchmark
- Holdout V1 benchmark
- Unseen V4 benchmark

Evaluation includes ranking metrics such as:

- NDCG@5
- Precision@5
- Recall@5

Hybrid ranking configurations were compared against skill-based and semantic-only baselines.

The current hybrid approach showed improved ranking metrics on the tested benchmarks compared with the skill-only baseline.

**Important:** These benchmarks use synthetic job listings and relevance labels. They demonstrate the behavior of the ranking system under controlled test conditions, not proven real-world job recommendation quality.

See [`evaluation/README.md`](evaluation/README.md) for detailed benchmark design, configurations, and results.

## Current Limitations

- The current job dataset is synthetic and relatively small.
- Recommendation quality has not yet been validated against real candidate-job interaction data.
- Semantic similarity depends on the embedding model and the descriptive text provided.
- The system does not currently learn ranking preferences from user feedback.
- Job retrieval is based on the available dataset rather than a live external job source.

## Future Improvements

- Evaluate recommendations against real or carefully curated relevance labels
- Add feedback-driven personalization
- Expand and improve job data coverage
- Add further ranking diagnostics and error analysis
- Improve API deployment and operational readiness
- Explore retrieval and ranking approaches for larger job collections


## Project Status

**Implemented and tested:** Candidate/job processing, skill matching, preference evaluation, semantic similarity, hybrid ranking, explanations, evaluation pipeline, FastAPI recommendation endpoints, and end-to-end API integration.

**Current milestone:** Functional backend MVP with 126 passing automated tests.

**Known limitations:** Evaluation uses synthetic job listings and relevance labels. Real-world recommendation quality has not yet been established.

**Future work:** Real-world relevance evaluation, expanded job data, feedback-driven personalization, and deployment improvements.

## License

To be decided.
