def assign_priority(results):
    fraud = results.get("fraud", {})
    logs = results.get("logs", {})
    root = results.get("root_cause", {})

    score = 0
    reasons = []

    # 🔴 Fraud Impact
    if fraud.get("fraud"):
        count = fraud.get("count", 0)
        score += min(count * 10, 50)   # cap at 50
        reasons.append(f"{count} fraud transactions")

    # 🟠 Log Impact
    if isinstance(logs, dict):
        issue = logs.get("issue", "")
        if issue != "No major threat":
            score += 20
            reasons.append("Suspicious log activity")

    # 🧠 Root Cause Confidence
    if isinstance(root, dict):
        if root.get("confidence") == "High":
            score += 30
            reasons.append("High confidence anomaly")
        elif root.get("confidence") == "Medium":
            score += 15

    # 🎯 Final Priority
    if score >= 60:
        level = "🔴 HIGH"
    elif score >= 30:
        level = "🟡 MEDIUM"
    else:
        level = "🟢 LOW"

    return {
        "level": level,
        "score": score,
        "reasons": reasons
    }