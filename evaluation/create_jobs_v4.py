
import json
from pathlib import Path


OUTPUT_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "jobs_v4.json"
)


JOBS = [
    {
        "job_id": "N401",
        "title": "LLM Application Developer Intern",
        "description": "Prototype conversational AI applications using prompt engineering, structured outputs, tool calling, and evaluation datasets. Integrate model responses into reliable application workflows.",
        "required_skills": ["Python", "LLM"],
        "preferred_skills": ["Prompt Engineering", "FastAPI", "JSON"],
        "experience_level": "intern",
        "role_category": "AI Engineering",
        "location": "Remote",
        "work_mode": "remote",
        "company": "Northstar AI"
    },
    {
        "job_id": "N402",
        "title": "Search Relevance Engineering Intern",
        "description": "Build search pipelines that retrieve documents using text representations and rank results using relevance signals. Analyze search quality and improve retrieval for user queries.",
        "required_skills": ["Python", "Information Retrieval"],
        "preferred_skills": ["Embeddings", "NLP", "Evaluation"],
        "experience_level": "intern",
        "role_category": "Search Engineering",
        "location": "Bengaluru",
        "work_mode": "hybrid",
        "company": "QueryWorks"
    },
    {
        "job_id": "N403",
        "title": "Recommendation Systems Intern",
        "description": "Develop personalized recommendation pipelines using user preferences, item features, ranking algorithms, and offline evaluation metrics.",
        "required_skills": ["Python", "Machine Learning"],
        "preferred_skills": ["Ranking", "Pandas", "Scikit-learn"],
        "experience_level": "intern",
        "role_category": "Machine Learning",
        "location": "Chennai",
        "work_mode": "onsite",
        "company": "RecoLabs"
    },
    {
        "job_id": "N404",
        "title": "Python Automation Intern",
        "description": "Write scripts to automate repetitive business operations, process files, call external services, and generate reports. Maintain readable code and troubleshoot failures.",
        "required_skills": ["Python", "Automation"],
        "preferred_skills": ["REST APIs", "Git", "SQL"],
        "experience_level": "intern",
        "role_category": "Software Engineering",
        "location": "Remote",
        "work_mode": "remote",
        "company": "TaskFlow"
    },
    {
        "job_id": "N405",
        "title": "Java Microservices Intern",
        "description": "Implement server-side business services in Java, expose REST endpoints, validate requests, and integrate services with relational data stores.",
        "required_skills": ["Java", "REST APIs"],
        "preferred_skills": ["Spring Boot", "SQL", "Git"],
        "experience_level": "intern",
        "role_category": "Backend Development",
        "location": "Bengaluru",
        "work_mode": "onsite",
        "company": "CoreStack Systems"
    },
    {
        "job_id": "N406",
        "title": "Database Engineering Intern",
        "description": "Design tables, write complex queries, analyze query plans, and improve data consistency and performance for transactional applications.",
        "required_skills": ["SQL", "Database Design"],
        "preferred_skills": ["PostgreSQL", "Python", "Normalization"],
        "experience_level": "intern",
        "role_category": "Database Engineering",
        "location": "Coimbatore",
        "work_mode": "onsite",
        "company": "DataFoundry"
    },
    {
        "job_id": "N407",
        "title": "React UI Engineering Intern",
        "description": "Develop reusable interface components, manage client-side state, implement responsive layouts, and connect web applications to backend services.",
        "required_skills": ["JavaScript", "React"],
        "preferred_skills": ["TypeScript", "CSS", "REST APIs"],
        "experience_level": "intern",
        "role_category": "Frontend Development",
        "location": "Remote",
        "work_mode": "remote",
        "company": "PixelSpring"
    },
    {
        "job_id": "N408",
        "title": "Node.js Platform Intern",
        "description": "Build application services using asynchronous JavaScript, implement API middleware, manage authentication, and persist application data.",
        "required_skills": ["JavaScript", "Node.js"],
        "preferred_skills": ["Express", "MongoDB", "REST APIs"],
        "experience_level": "intern",
        "role_category": "Backend Development",
        "location": "Chennai",
        "work_mode": "hybrid",
        "company": "WebOrbit"
    },
    {
        "job_id": "N409",
        "title": "Business Intelligence Intern",
        "description": "Translate business questions into analytical reports, build KPI dashboards, and communicate operational trends to nontechnical stakeholders.",
        "required_skills": ["SQL", "Power BI"],
        "preferred_skills": ["Excel", "Data Visualization", "Statistics"],
        "experience_level": "intern",
        "role_category": "Business Intelligence",
        "location": "Coimbatore",
        "work_mode": "onsite",
        "company": "InsightBridge"
    },
    {
        "job_id": "N410",
        "title": "Data Pipeline Intern",
        "description": "Collect data from multiple sources, transform records into consistent schemas, schedule processing jobs, and monitor pipeline reliability.",
        "required_skills": ["Python", "ETL"],
        "preferred_skills": ["SQL", "Airflow", "Data Warehousing"],
        "experience_level": "intern",
        "role_category": "Data Engineering",
        "location": "Chennai",
        "work_mode": "hybrid",
        "company": "StreamForge"
    },
    {
        "job_id": "N411",
        "title": "Cloud Infrastructure Intern",
        "description": "Provision cloud resources, configure access controls, monitor deployed services, and support infrastructure automation and reliability practices.",
        "required_skills": ["AWS", "Linux"],
        "preferred_skills": ["Terraform", "Docker", "Networking"],
        "experience_level": "intern",
        "role_category": "Cloud Engineering",
        "location": "Bengaluru",
        "work_mode": "hybrid",
        "company": "CloudHarbor"
    },
    {
        "job_id": "N412",
        "title": "CI/CD Engineering Intern",
        "description": "Maintain automated build and deployment workflows, run test suites in pipelines, investigate failed builds, and improve developer delivery processes.",
        "required_skills": ["Git", "CI/CD"],
        "preferred_skills": ["Docker", "Linux", "Python"],
        "experience_level": "intern",
        "role_category": "DevOps Engineering",
        "location": "Remote",
        "work_mode": "remote",
        "company": "ShipShape"
    },
    {
        "job_id": "N413",
        "title": "Application Security Intern",
        "description": "Review web application security, identify common vulnerabilities, test authentication and authorization controls, and document remediation recommendations.",
        "required_skills": ["Cybersecurity", "Web Security"],
        "preferred_skills": ["Python", "OWASP", "Networking"],
        "experience_level": "intern",
        "role_category": "Cybersecurity",
        "location": "Bengaluru",
        "work_mode": "onsite",
        "company": "SecurePath"
    },
    {
        "job_id": "N414",
        "title": "Software Quality Engineering Intern",
        "description": "Create test plans, automate regression scenarios, verify application behavior, and report reproducible defects across software releases.",
        "required_skills": ["Software Testing", "Pytest"],
        "preferred_skills": ["Selenium", "Python", "CI/CD"],
        "experience_level": "intern",
        "role_category": "Quality Assurance",
        "location": "Remote",
        "work_mode": "remote",
        "company": "QualityLoop"
    },
    {
        "job_id": "N415",
        "title": "Computer Vision Research Intern",
        "description": "Prepare image datasets, experiment with visual recognition models, measure prediction quality, and develop prototypes for image-based applications.",
        "required_skills": ["Python", "Computer Vision"],
        "preferred_skills": ["OpenCV", "Deep Learning", "NumPy"],
        "experience_level": "intern",
        "role_category": "Computer Vision",
        "location": "Chennai",
        "work_mode": "hybrid",
        "company": "VisionCraft"
    },
    {
        "job_id": "N416",
        "title": "NLP Data Preparation Intern",
        "description": "Clean and annotate text corpora, inspect language data quality, prepare training and evaluation splits, and support text classification experiments.",
        "required_skills": ["Python", "NLP"],
        "preferred_skills": ["Pandas", "Text Processing", "Machine Learning"],
        "experience_level": "intern",
        "role_category": "NLP Engineering",
        "location": "Remote",
        "work_mode": "remote",
        "company": "LinguaData"
    },
    {
        "job_id": "N417",
        "title": "Embedded Software Intern",
        "description": "Develop low-level software modules, debug hardware interactions, inspect memory and timing behavior, and test software on embedded platforms.",
        "required_skills": ["C", "Embedded Systems"],
        "preferred_skills": ["Linux", "Networking", "Debugging"],
        "experience_level": "intern",
        "role_category": "Embedded Software",
        "location": "Coimbatore",
        "work_mode": "onsite",
        "company": "CircuitPeak"
    },
    {
        "job_id": "N418",
        "title": "Product Analytics Intern",
        "description": "Analyze user activity, define product success metrics, investigate funnel behavior, and communicate data-backed suggestions for product improvements.",
        "required_skills": ["SQL", "Statistics"],
        "preferred_skills": ["Python", "Experimentation", "Data Visualization"],
        "experience_level": "intern",
        "role_category": "Data Analytics",
        "location": "Remote",
        "work_mode": "remote",
        "company": "ProductLens"
    },
    {
        "job_id": "N419",
        "title": "Full Stack Application Intern",
        "description": "Deliver application features across browser interfaces and server APIs, connect frontend workflows to persistent storage, and debug end-to-end behavior.",
        "required_skills": ["JavaScript", "React", "Node.js"],
        "preferred_skills": ["MongoDB", "REST APIs", "Git"],
        "experience_level": "intern",
        "role_category": "Full Stack Development",
        "location": "Bengaluru",
        "work_mode": "hybrid",
        "company": "AppMosaic"
    },
    {
        "job_id": "N420",
        "title": "MLOps Engineering Intern",
        "description": "Package machine learning applications, automate model testing and deployment, track experiment artifacts, and monitor model-serving pipelines.",
        "required_skills": ["Python", "Machine Learning"],
        "preferred_skills": ["Docker", "CI/CD", "FastAPI"],
        "experience_level": "intern",
        "role_category": "MLOps Engineering",
        "location": "Chennai",
        "work_mode": "hybrid",
        "company": "ModelRail"
    }
]


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:
        json.dump(JOBS, file, indent=2, ensure_ascii=False)

    print(f"Created: {OUTPUT_PATH}")
    print(f"Jobs: {len(JOBS)}")


if __name__ == "__main__":
    main()
