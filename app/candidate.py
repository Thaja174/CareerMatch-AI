
from dataclasses import dataclass, field

from app.normalization import normalize_skills


VALID_WORK_MODES = {"remote", "hybrid", "onsite"}


def normalize_preferences(values: list[str]) -> list[str]:
    normalized = []

    for value in values:
        value = value.strip().lower()

        if value and value not in normalized:
            normalized.append(value)

    return normalized


@dataclass
class CandidateProfile:

    skills: list[str]

    experience_level: str | None = None

    preferred_roles: list[str] = field(default_factory=list)

    preferred_work_modes: list[str] = field(default_factory=list)

    preferred_locations: list[str] = field(default_factory=list)

    required_work_mode: str | None = None

    required_location: str | None = None

    def __post_init__(self):

        if not isinstance(self.skills, list):
            raise ValueError("Skills must be a list")

        if not all(isinstance(skill, str) for skill in self.skills):
            raise ValueError("Skills must contain strings")

        self.skills = normalize_skills(self.skills)

        self.preferred_roles = normalize_preferences(
            self.preferred_roles
        )

        self.preferred_work_modes = normalize_preferences(
            self.preferred_work_modes
        )

        self.preferred_locations = normalize_preferences(
            self.preferred_locations
        )

        if self.required_work_mode is not None:
            self.required_work_mode = (
                self.required_work_mode.strip().lower()
            )

            if self.required_work_mode not in VALID_WORK_MODES:
                raise ValueError("Invalid required work mode")

        if self.required_location is not None:
            self.required_location = (
                self.required_location.strip().lower()
            )
