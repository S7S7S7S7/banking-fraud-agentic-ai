from log_analyzer import analyze_logs
from priority_agent import assign_priority
from resolution_engine import suggest_resolution
from root_cause_engine import analyze_root_cause


def execute_plan(plan, df=None, logs=None, fraud=None):
    results = {}

    if not plan or "steps" not in plan:
        return {"error": "Invalid plan"}

    for step in plan["steps"]:
        agent = step.get("agent")

        if agent == "fraud_detection_agent":
            results["fraud"] = fraud

        elif agent == "log_analysis_agent":
            results["logs"] = analyze_logs(logs) if logs else {}

        elif agent == "root_cause_agent":
            results["root_cause"] = analyze_root_cause(results.get("fraud"),results.get("logs"))

        elif agent == "priority_agent":
            results["priority"] = assign_priority(results)

        elif agent == "resolution_agent":
            results["resolution"] = suggest_resolution(results)

    return results