def generate_explanation(data):
    reasons = []

    # Convert safely
    amount = int(data.get("amount", 0))
    avg_amount = int(data.get("avg_amount", 0))
    txn_count = int(data.get("transaction_count", 1))
    location_change = data.get("location_change", False)
    new_device = data.get("new_device", False)

    print("DEBUG:", amount, avg_amount, txn_count, location_change, new_device)

    # 🔥 Improved Conditions
    if avg_amount > 0 and amount > avg_amount * 1.3:
        reasons.append(
            f"transaction amount ₹{amount} is higher than usual average ₹{avg_amount}"
        )

    if txn_count >= 3:
        reasons.append(
            f"{txn_count} transactions detected in a short duration"
        )

    if location_change:
        reasons.append("transaction from an unusual location")

    if new_device:
        reasons.append("login from an unrecognized device")

    # 🎯 Dynamic Risk
    if len(reasons) >= 3:
        risk = "HIGH"
    elif len(reasons) == 2:
        risk = "MEDIUM"
    elif len(reasons) == 1:
        risk = "LOW"
    else:
        risk = "NORMAL"

    if reasons:
        explanation = f"""
🚨 Suspicious Activity Detected

The system identified the following anomalies:
- {'\n- '.join(reasons)}

⚠ Risk Level: {risk}

✅ Recommended Actions:
- Verify customer identity
- Monitor account activity
- Enable multi-factor authentication
"""
    else:
        explanation = "✅ No significant anomaly detected. Transactions appear normal."

    return explanation.strip()