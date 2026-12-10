
import json
import tempfile
import unittest

from pathlib import Path

from app.data_loader import load_jobs, validate_jobs


class TestDataLoader(unittest.TestCase):

    def test_load_sample_dataset(self):
        jobs = load_jobs()

        self.assertEqual(len(jobs), 6)
        self.assertEqual(jobs[0]["job_id"], "J001")

    def test_dataset_has_unique_ids(self):
        jobs = load_jobs()

        ids = [job["job_id"] for job in jobs]

        self.assertEqual(len(ids), len(set(ids)))

    def test_reject_non_list_dataset(self):
        with self.assertRaises(ValueError):
            validate_jobs({"job_id": "J001"})

    def test_reject_missing_fields(self):
        with self.assertRaises(ValueError):
            validate_jobs([
                {
                    "job_id": "J001",
                    "title": "Python Intern"
                }
            ])

    def test_reject_duplicate_ids(self):
        job = load_jobs()[0]

        with self.assertRaises(ValueError):
            validate_jobs([job, job])

    def test_reject_invalid_skill_type(self):
        job = load_jobs()[0].copy()

        job["required_skills"] = "Python"

        with self.assertRaises(ValueError):
            validate_jobs([job])

    def test_load_from_custom_path(self):
        jobs = load_jobs()

        with tempfile.TemporaryDirectory() as temp_dir:

            path = Path(temp_dir) / "jobs.json"

            with path.open("w", encoding="utf-8") as file:
                json.dump(jobs[:1], file)

            result = load_jobs(path)

            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["job_id"], "J001")


    def test_reject_empty_title(self):
        job = load_jobs()[0].copy()
        job["title"] = "   "

        with self.assertRaises(ValueError):
            validate_jobs([job])

    def test_reject_null_description(self):
        job = load_jobs()[0].copy()
        job["description"] = None

        with self.assertRaises(ValueError):
            validate_jobs([job])

    def test_reject_invalid_work_mode(self):
        job = load_jobs()[0].copy()
        job["work_mode"] = "flexible"

        with self.assertRaises(ValueError):
            validate_jobs([job])

    def test_reject_empty_skill(self):
        job = load_jobs()[0].copy()
        job["required_skills"] = ["Python", "  "]

        with self.assertRaises(ValueError):
            validate_jobs([job])

    def test_reject_duplicate_ids_with_whitespace(self):
        job1 = load_jobs()[0].copy()
        job2 = job1.copy()
        job2["job_id"] = " " + job1["job_id"] + " "

        with self.assertRaises(ValueError):
            validate_jobs([job1, job2])

if __name__ == "__main__":
    unittest.main()
