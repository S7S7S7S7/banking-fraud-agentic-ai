def analyze_root_cause(fraud_result, log_result):
    if fraud_result and fraud_result.get("fraud"):
        count = fraud_result.get("count", 0)

        return {
            "summary": f"{count} suspicious transactions detected",
            "reason": "Transactions exceed threshold or from unknown locations",
            "pattern": "Potential fraud pattern (high-value / unusual location)",
            "confidence": "High" if count > 5 else "Medium"
        }

    if isinstance(log_result, dict):
        issue = log_result.get("issue", "No issue")
        if issue != "No major threat":
            return {
                "summary": "System anomaly detected",
                "reason": issue,
                "pattern": "Log-based anomaly",
                "confidence": "Medium"
            }

    return {
        "summary": "No major issue detected",
        "reason": "Normal system behavior",
        "pattern": "No anomaly",
        "confidence": "Low"
    }