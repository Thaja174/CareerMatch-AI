
def normalize_skills(skills: list[str]) -> list[str]:
    """
    Normalize skill names by removing whitespace,
    converting to lowercase, and removing duplicates.
    """

    normalized = []

    for skill in skills:
        skill = skill.strip().lower()

        if skill and skill not in normalized:
            normalized.append(skill)

    return normalized
