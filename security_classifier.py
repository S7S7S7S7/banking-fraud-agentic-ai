def classify_security_issue(user_input):
    text = user_input.lower()
    
    if "fraud" in text:
        return "Fraud Detection"
    elif "login" in text:
        return "Unauthorized Access"
    
    return "General Security Issue"