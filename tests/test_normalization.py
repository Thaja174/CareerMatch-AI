
import unittest

from app.normalization import normalize_skills


class TestNormalizeSkills(unittest.TestCase):

    def test_lowercase_and_whitespace(self):
        skills = [" Python ", "FASTAPI", " SQL "]

        result = normalize_skills(skills)

        self.assertEqual(
            result,
            ["python", "fastapi", "sql"]
        )

    def test_remove_duplicates(self):
        skills = ["Python", "python", "PYTHON"]

        result = normalize_skills(skills)

        self.assertEqual(result, ["python"])

    def test_remove_empty_strings(self):
        skills = ["Python", "", "   ", "SQL"]

        result = normalize_skills(skills)

        self.assertEqual(result, ["python", "sql"])

    def test_empty_list(self):
        result = normalize_skills([])

        self.assertEqual(result, [])
