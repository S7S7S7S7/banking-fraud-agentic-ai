def analyze_logs(logs):
    logs = logs.lower()
    
    if "failed login" in logs:
        return {"issue": "Brute Force Attack"}
    elif "unauthorized" in logs:
        return {"issue": "Unauthorized Access"}
    
    return {"issue": "No major threat"}