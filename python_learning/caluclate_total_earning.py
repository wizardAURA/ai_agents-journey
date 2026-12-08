def calculate_total_earnings(gross_earnings: float)->dict:
    """Calculates final take-home money in INR after a 15% platform fee and a 30% tax on earnings above 1,200,000."""
    platform_fee = gross_earnings * 0.15
    taxable_income = max(0,gross_earnings - platform_fee)
    if taxable_income > 1200000:
        tax = (taxable_income - 1200000) * 0.30
    else:
        tax = 0


    take_home = gross_earnings - platform_fee - tax
    return {
        "gross_earnings": gross_earnings,
        "platform_fee": platform_fee,
        "tax": tax,
        "take_home": take_home
    }