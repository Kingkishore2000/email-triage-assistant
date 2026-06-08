def requires_review(
    urgency,
    category
):

    if urgency == "High":
        return True

    if category == "Complaint":
        return True

    return False