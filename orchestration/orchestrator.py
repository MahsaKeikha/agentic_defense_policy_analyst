from AGENTS import (
    capability_agent,
    legal_ethics_agent,
    policy_agent,
    risk_agent,
    source_agent,
)
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "system": "F147",
        "source": source_agent.run(case),
        "capability": capability_agent.run(case),
        "policy": policy_agent.run(case),
        "legal_ethics": legal_ethics_agent.run(case),
        "risk": risk_agent.run(case),
    }
    governance = authorize("release_policy_support_package", case.get("governance", {}))
    if any(
        result[key]["status"] == "missing_input"
        for key in ("source", "capability", "policy", "legal_ethics", "risk")
    ):
        governance = {
            **governance,
            "allowed": False,
            "reason": "Required subject is missing",
        }
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
