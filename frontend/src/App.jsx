
import { useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000/recommend";

function App() {
  const [skills, setSkills] = useState(
    "Python, Machine Learning, FastAPI, SQL, Git"
  );
  const [experience, setExperience] = useState("beginner");
  const [role, setRole] = useState("AI Engineering");
  const [location, setLocation] = useState("Coimbatore");
  const [preferredWorkMode, setPreferredWorkMode] = useState("remote");
const [requiredWorkMode, setRequiredWorkMode] = useState("");
const [requiredLocation, setRequiredLocation] = useState("");

  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [hasSearched, setHasSearched] = useState(false);

  const handleSubmit = async (event) => {
    event.preventDefault();

    setLoading(true);
    setError("");
    setRecommendations([]);
    setHasSearched(false);

    const candidate = {
      skills: skills.split(",").map((skill) => skill.trim()).filter(Boolean),
      experience_level: experience,
      preferred_roles: role ? [role] : [],
      preferred_locations:
        location && location !== "Anywhere" ? [location] : [],
      preferred_work_modes: preferredWorkMode
        ? [preferredWorkMode]
        : [],
      required_work_mode: requiredWorkMode || null,
      required_location: requiredLocation.trim() || null,
      top_k: 5,
    };

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(candidate),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "The recommendation request failed."
        );
      }

      setRecommendations(data.recommendations);
      setHasSearched(true);
    } catch (err) {
      setError(
        err.message === "Failed to fetch"
          ? "Unable to connect to CareerMatch AI. Check that the FastAPI server is running."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="navbar">
        <div className="brand">
          <span className="brand-icon">CM</span>
          <span>CareerMatch <strong>AI</strong></span>
        </div>
        <span className="nav-label">Semantic Job Recommendation Engine</span>
      </header>

      <main className="main-content">
        <section className="hero">
          <span className="eyebrow">AI-POWERED CAREER DISCOVERY</span>
          <h1>
            Find opportunities
            <br />
            that <span>match your potential.</span>
          </h1>
          <p>
            Discover personalized job recommendations based on your skills,
            interests, and career preferences.
          </p>
        </section>

        <section className="profile-card">
          <div className="card-heading">
            <div>
              <span className="step-label">STEP 01</span>
              <h2>Build your candidate profile</h2>
              <p>Tell us what you're looking for.</p>
            </div>
            <div className="profile-icon">♙</div>
          </div>

          <form onSubmit={handleSubmit}>
            <label htmlFor="skills">Your skills</label>
            <textarea
              id="skills"
              value={skills}
              onChange={(event) => setSkills(event.target.value)}
              placeholder="Python, SQL, Machine Learning..."
              required
            />

            <div className="form-grid">
              <div>
                <label htmlFor="experience">Experience level</label>
                <select
                  id="experience"
                  value={experience}
                  onChange={(event) => setExperience(event.target.value)}
                >
                  <option value="beginner">Beginner</option>
                  <option value="intern">Intern</option>
                  <option value="intermediate">Intermediate</option>
                  <option value="experienced">Experienced</option>
                </select>
              </div>

              <div>
                <label htmlFor="role">Preferred role</label>
                <select
                  id="role"
                  value={role}
                  onChange={(event) => setRole(event.target.value)}
                >
                  <option>AI Engineering</option>
                  <option>Backend Development</option>
                  <option>Machine Learning</option>
                  <option>Software Engineering</option>
                  <option>Data Analytics</option>
                </select>
              </div>

              <div>
                <label htmlFor="location">Preferred location</label>
                <select
                  id="location"
                  value={location}
                  onChange={(event) => setLocation(event.target.value)}
                >
                  <option>Coimbatore</option>
                  <option>Bengaluru</option>
                  <option>Chennai</option>
                  <option>Hyderabad</option>
                  <option>Anywhere</option>
                </select>
              </div>

              <div>
                <label htmlFor="preferredWorkMode">Preferred work mode</label>
                <select
                  id="preferredWorkMode"
                  value={preferredWorkMode}
                  onChange={(event) => setPreferredWorkMode(event.target.value)}
                >
                  <option value="">Any work mode</option>
                  <option value="remote">Remote</option>
                  <option value="hybrid">Hybrid</option>
                  <option value="onsite">On-site</option>


                </select>
              </div>

              <div>
                <label htmlFor="requiredWorkMode">Must-have work mode</label>
                <select
                  id="requiredWorkMode"
                  value={requiredWorkMode}
                  onChange={(event) => setRequiredWorkMode(event.target.value)}
                >
                  <option value="">No strict requirement</option>
                  <option value="remote">Remote only</option>
                  <option value="hybrid">Hybrid only</option>
                  <option value="onsite">On-site only</option>
                </select>
              </div>

              <div>
                <label htmlFor="requiredLocation">Must-have location</label>
                <input
                  id="requiredLocation"
                  type="text"
                  value={requiredLocation}
                  onChange={(event) => setRequiredLocation(event.target.value)}
                  placeholder="Optional, e.g. Bengaluru"
                />
              </div>
            </div>

            <button
              type="submit"
              className="submit-button"
              disabled={loading}
            >
              {loading ? "Finding your matches..." : "Find matching opportunities"}
              {!loading && <span>→</span>}
            </button>
          </form>
        </section>

        {error && (
          <div className="error-message" role="alert">
            <strong>Something went wrong</strong>
            <p>{error}</p>
          </div>
        )}

        {recommendations.length > 0 && (
          <section className="results-section">
            <div className="results-heading">
              <div>
                <span className="step-label">STEP 02</span>
                <h2>Your recommended opportunities</h2>
                <p>
                  CareerMatch AI found {recommendations.length} matching jobs.
                </p>
              </div>
            </div>

            {recommendations.map((job) => (
              <article className="job-card" key={job.job_id}>
                <div className="job-top">
                  <div>
                    <span className="company-name">{job.company}</span>
                    <h3>{job.title}</h3>
                    <p className="job-meta">
                      {job.role_category} · {job.location} · {job.work_mode}
                    </p>
                  </div>

                  <div className="match-score">
                    <strong>{(job.score * 100).toFixed(1)}%</strong>
                    <span>Match score</span>
                  </div>
                </div>

                <p className="job-description">{job.description}</p>

                <div className="skill-group">
                  <span className="skill-label">Required skills</span>
                  <div className="skill-tags">
                    {job.required_skills.map((skill) => (
                      <span
                        className={
                          job.matched_required_skills.some(
                            (matched) => matched.toLowerCase() === skill.toLowerCase()
                          )
                            ? "skill-tag matched"
                            : "skill-tag missing"
                        }
                        key={skill}
                      >
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="score-details">
                  <span>
                    Skill match: {(job.skill_score * 100).toFixed(1)}%
                  </span>
                  <span>
                    Preference: {(job.preference_score * 100).toFixed(1)}%
                  </span>
                  <span>
                    Semantic: {(job.semantic_score * 100).toFixed(1)}%
                  </span>
                </div>

                <details className="explanation">
                  <summary>Why is this job recommended?</summary>
                  <ul>
                    {job.explanation.reasons.map((reason, index) => (
                      <li key={index}>{reason}</li>
                    ))}
                  </ul>
                </details>
              </article>
            ))}
          </section>
        )}
          {hasSearched && recommendations.length === 0 && !error && (
            <section className="results-section">
              <div className="error-message">
                <strong>No matching opportunities found</strong>
                <p>
                  Try adjusting your skills, preferred role, or strict work
                  mode and location requirements.
                </p>
              </div>
            </section>
          )}
        <footer>
          CareerMatch AI <span>•</span> Personalized job discovery
        </footer>
      </main>
    </div>
  );
}

export default App;
