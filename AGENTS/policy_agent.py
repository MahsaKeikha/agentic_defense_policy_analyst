from AGENTS.review import prepare_review

ROLE = "policy option analysis"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
