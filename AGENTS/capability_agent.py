from AGENTS.review import prepare_review

ROLE = "high-level capability context"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
