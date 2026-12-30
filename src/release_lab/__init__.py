import os


def calculate_net_price(gross: float, tax_rate: float) -> float:
    return round(gross / (1 + tax_rate), 2)


def calculate_gross_price(net: float, tax_rate: float) -> float:
    return round(net * (1 + tax_rate), 2)
