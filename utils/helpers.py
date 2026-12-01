def lbs_to_kg(lbs):
    """Convert pounds to kilograms."""
    return lbs * 0.45359237


def kg_to_lbs(kg):
    """Convert kilograms to pounds."""
    return kg / 0.45359237


def inches_to_cm(inches):
    """Convert inches to centimeters."""
    return inches * 2.54


def cm_to_meters(cm):
    """Convert centimeters to meters."""
    return cm / 100.0


def format_decimal(value, places=2):
    """Safely format numeric values to strings with specified decimal places."""
    try:
        return f"{float(value):.{places}f}"
    except (ValueError, TypeError):
        return "N/A"
