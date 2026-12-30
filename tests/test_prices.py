from release_lab import calculate_gross_price, calculate_net_price


def test_gross_price():
    assert calculate_gross_price(100, 0.19) == 120.0


def test_net_price():
    assert calculate_net_price(119, 0.19) == 100.0
