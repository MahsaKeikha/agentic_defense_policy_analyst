from AGENTS.review import prepare_review

ROLE = "strategic risk and escalation review"


def run(case: dict) -> dict:
    return prepare_review(ROLE, case)
