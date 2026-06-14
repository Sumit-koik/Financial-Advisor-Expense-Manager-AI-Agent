def smart_advice(total, income):

    if total > income:
        return "You are overspending!"

    elif total > income * 0.7:
        return "Spending is high."

    elif total < income * 0.3:
        return "Great! You are saving well."

    return "Balanced spending."