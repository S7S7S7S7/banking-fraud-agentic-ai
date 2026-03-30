def detect_fraud(df):
    results = []

    for _, row in df.iterrows():
        reasons = []

        if row.get("amount", 0) > 100000:
            reasons.append("High transaction amount")

        if row.get("location") == "Unknown":
            reasons.append("Suspicious location")

        results.append({
            "is_fraud": len(reasons) > 0,
            "reasons": reasons,
            "amount": row.get("amount"),
            "location": row.get("location")
        })

    return results