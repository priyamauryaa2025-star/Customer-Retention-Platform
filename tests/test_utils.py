from src.utils import categorize_tenure


def test_new_customer():
    assert categorize_tenure(6) == "New Customers (0-12 Months)"


def test_medium_term_customer():
    assert categorize_tenure(24) == "Medium-term Customers (13-36 Months)"


def test_long_term_customer():
    assert categorize_tenure(48) == "Long-term Customers (Above 36 Months)"


def test_boundary_12_months():
    assert categorize_tenure(12) == "New Customers (0-12 Months)"


def test_boundary_36_months():
    assert categorize_tenure(36) == "Medium-term Customers (13-36 Months)"