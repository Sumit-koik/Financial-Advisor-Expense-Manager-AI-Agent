def categorize_expense(text):

    text = text.lower()

    if "zomato" in text or "dominos" in text:
        return "Food"

    elif "uber" in text:
        return "Transport"

    elif "amazon" in text:
        return "Shopping"

    return "Other"