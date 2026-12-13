
def calculate_difference(val1, val2):
    """Return the difference between two numbers (val1 minus val2)."""
    return val1 - val2


def classify_weight(mass_g):
    """Classify a penguin's body mass in grams into 'Heavy' (4500g+) or 'Standard'."""
    if mass_g >= 4500:
        return "Heavy"
    return "Standard"
