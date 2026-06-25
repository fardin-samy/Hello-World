def summarize(case_type, message):

    summaries = {
        "wrong_transfer":
            "Customer reports sending money to the wrong recipient.",

        "payment_failed":
            "Customer reports a failed payment or deducted balance.",

        "refund_request":
            "Customer is requesting a refund.",

        "phishing_or_social_engineering":
            "Customer reports a possible phishing or social engineering attempt.",

        "other":
            "Customer reported an issue requiring review."
    }

    return summaries[case_type]