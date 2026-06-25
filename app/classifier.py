def classify_case(message: str):

    text = message.lower()

    if any(word in text for word in [
        "wrong number",
        "wrong transfer",
        "sent to wrong",
        "wrong recipient"
    ]):
        return "wrong_transfer", 0.95

    if any(word in text for word in [
        "payment failed",
        "balance deducted",
        "transaction failed"
    ]):
        return "payment_failed", 0.92

    if any(word in text for word in [
        "refund",
        "money back",
        "return my money"
    ]):
        return "refund_request", 0.90

    if any(word in text for word in [
        "otp",
        "pin",
        "password",
        "scam",
        "fraud",
        "phishing"
    ]):
        return "phishing_or_social_engineering", 0.98

    return "other", 0.60