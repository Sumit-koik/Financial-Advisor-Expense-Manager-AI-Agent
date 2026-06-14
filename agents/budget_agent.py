def budget_status(total):

    if total > 20000:
        return "Overspending"

    elif total > 15000:
        return "Near Budget Limit"

    return "Healthy Spending"