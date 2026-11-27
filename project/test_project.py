from project import validate_headers
from project import validate_row_lengths
from project import calculate_business_metrics
from project import create_email_body


def test_validate_headers():
    expected = ["Customer_id", "Age", "Gender"]

    assert validate_headers(expected, expected) == True

def test_validate_headers_incorrect():
    expected = ["Customer_id", "Age", "Gender"]
    actual = ["Customer_id", "Age", "WrongColumn"]

    assert validate_headers(actual, expected) == False


def test_validate_row_lengths():
    rows = [
        ["1001", "30", "Female"],
        ["1002", "25", "Male"]
    ]

    assert validate_row_lengths(rows, 3) == None

def test_validate_row_lengths_incorrect():
    rows = [
        ["1001", "30", "Female"],
        ["1002", "25"]
    ]

    assert validate_row_lengths(rows, 3) == (3, 2)



def test_calculate_business_metrics():
    rows = [
    ["1001", "30", "1", "100.0", "2", "01.01.26", "50.0", "1", "10", "0", "1", "1"],
    ["1002", "25", "0", "200.0", "3", "02.01.26", "100.0", "2", "20", "1", "0", "0"],
    ["1001", "30", "1", "100.0", "2", "03.01.26", "150.0", "1", "15", "0", "1", "1"]
]
    result = calculate_business_metrics(rows)

    assert result["total_records"] == 3
    assert result["unique_customers"] == 2
    assert result["total_revenue"] == 400.0
    assert result["average_purchase_value"] == 100.0
    assert result["total_purchases"] == 7
    assert round(result["average_age"], 2) == 28.33
    assert round(result["female_percentage"], 2) == 66.67
    assert round(result["male_percentage"], 2) == 33.33
    assert result["most_common_payment_method"] == "1"
    assert round(result["voucher_percentage"], 2) == 66.67
    assert round(result["newsletter_percentage"], 2) == 66.67


def test_create_email_body():
    metrics = {
        "total_records": 100,
        "unique_customers": 100,
        "average_age": 35.5,
        "female_percentage": 60.0,
        "male_percentage": 40.0,
        "total_revenue": 5000.0,
        "average_purchase_value": 50.0,
        "total_purchases": 200,
        "most_common_payment_method": "1",
        "voucher_percentage": 25.0,
        "newsletter_percentage": 30.0
    }

    result = create_email_body(metrics)

    assert "ONLINE SHOP CUSTOMER SALES REPORT" in result
    assert "Total customer records: 100" in result
    assert "Total revenue: $5,000.00" in result
    assert "Most common payment method: Card" in result
