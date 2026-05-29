def should_escalate(response):

    text = response.lower()

    keywords = [
        "refund",
        "legal",
        "lawsuit",
        "fraud",
        "human",
        "manager"
    ]

    if "escalate" in text:
        return True

    for word in keywords:
        if word in text:
            return True

    return False
