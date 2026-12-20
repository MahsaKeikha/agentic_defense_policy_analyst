from AGENTS.review import prepare_review

ROLE = "legal and ethical constraints"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
