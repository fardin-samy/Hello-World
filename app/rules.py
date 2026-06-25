def get_severity(case_type):

    mapping = {
        "wrong_transfer": "high",
        "payment_failed": "high",
        "refund_request": "low",
        "phishing_or_social_engineering": "critical",
        "other": "low"
    }

    return mapping[case_type]

def get_department(case_type):

    mapping = {
        "wrong_transfer": "dispute_resolution",
        "payment_failed": "payments_ops",
        "refund_request": "customer_support",
        "phishing_or_social_engineering": "fraud_risk",
        "other": "customer_support"
    }

    return mapping[case_type]