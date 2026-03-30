def plan_actions(user_input=None, has_data=False, has_logs=False):
    plan = {
        "steps": []
    }

    step_no = 1

    if has_data:
        plan["steps"].append({
            "step": step_no,
            "agent": "fraud_detection_agent",
            "action": "Analyze transactions and detect fraud"
        })
        step_no += 1

    if has_logs:
        plan["steps"].append({
            "step": step_no,
            "agent": "log_analysis_agent",
            "action": "Analyze system logs for anomalies"
        })
        step_no += 1

    if user_input:
        plan["steps"].append({
            "step": step_no,
            "agent": "root_cause_agent",
            "action": "Identify root cause of the issue"
        })
        step_no += 1

        plan["steps"].append({
            "step": step_no,
            "agent": "priority_agent",
            "action": "Assign priority based on severity"
        })
        step_no += 1

        plan["steps"].append({
            "step": step_no,
            "agent": "resolution_agent",
            "action": "Suggest resolution steps"
        })
        step_no += 1

    return plan