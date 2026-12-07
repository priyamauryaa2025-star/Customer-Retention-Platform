def categorize_tenure(months):
    if months <= 12:
        return "New Customers (0-12 Months)"
    elif months <= 36:
        return "Medium-term Customers (13-36 Months)"
    else:
        return "Long-term Customers (Above 36 Months)"