def suggest_resolution(results):
    priority = results.get("priority", {})
    root = results.get("root_cause", {})
    fraud = results.get("fraud", {})

    actions = []

    level = priority.get("level", "LOW")

    # 🔴 HIGH PRIORITY
    if "HIGH" in level:
        actions.extend([
            "Immediately block suspicious accounts",
            "Trigger multi-factor authentication (MFA)",
            "Freeze high-value transactions temporarily",
            "Notify fraud investigation team",
            "Audit recent transactions for linked accounts"
        ])

    # 🟡 MEDIUM PRIORITY
    elif "MEDIUM" in level:
        actions.extend([
            "Flag transactions for manual review",
            "Send alert notification to user",
            "Enable additional verification checks",
            "Monitor account activity closely"
        ])

    # 🟢 LOW PRIORITY
    else:
        actions.extend([
            "No immediate action required",
            "Continue monitoring transactions"
        ])

    # 🧠 Root Cause-Based Actions
    if isinstance(root, dict):
        pattern = root.get("pattern", "")

        if "location" in pattern.lower():
            actions.append("Restrict transactions from unknown locations")

        if "high-value" in pattern.lower():
            actions.append("Set transaction amount limits")

    # 🔍 Fraud Count-Based Actions
    if fraud.get("count", 0) > 10:
        actions.append("Perform deep audit for potential coordinated fraud attack")

    return actions