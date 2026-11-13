import csv
import re
import smtplib
import ssl
import os
import math
from datetime import datetime
from textwrap import dedent
from email.message import EmailMessage
from getpass import getpass

def validate_headers(headers, expected_headers):
    return headers == expected_headers


def validate_row_lengths(rows, expected_column_count):
    for row_number, row in enumerate(rows, start=2):
        if len(row) != expected_column_count:
            return row_number, len(row)
    return None

def calculate_business_metrics(rows):
    total_records = len(rows)

    customer_ids = [row[0] for row in rows]
    unique_customers = len(set(customer_ids))

    total_revenue = sum(
        float(row[3]) for row in rows if row[3].strip() != ""
    )

    purchase_values = [
        float(row[6]) for row in rows if row[6].strip() != ""
    ]

    average_purchase_value = (
        sum(purchase_values) / len(purchase_values)
        if purchase_values else 0
    )

    total_purchases = sum(
        int(row[4]) for row in rows if row[4].strip() != ""
    )

    ages = [
        int(row[1]) for row in rows if row[1].strip() != ""
    ]
    average_age = sum(ages) / len(ages) if ages else 0

    genders = [row[2] for row in rows if row[2].strip() != ""]

    female_percentage = (
        genders.count("1") / len(genders) * 100
        if genders else 0
    )

    male_percentage = (
        genders.count("0") / len(genders) * 100
        if genders else 0
    )

    payment_methods = [
        row[7] for row in rows if row[7].strip() != ""
    ]

    most_common_payment_method = (
        max(set(payment_methods), key=payment_methods.count)
        if payment_methods else "Unknown"
    )

    vouchers = [
        row[11] for row in rows if row[11].strip() != ""
    ]

    voucher_percentage = (
        vouchers.count("1") / len(vouchers) * 100
        if vouchers else 0
    )

    newsletters = [
        row[10] for row in rows if row[10].strip() != ""
    ]
    newsletter_percentage = (
        newsletters.count("1") / len(newsletters) * 100
        if newsletters else 0
    )

    return {
        "total_records": total_records,
        "unique_customers": unique_customers,
        "total_revenue": total_revenue,
        "average_purchase_value": average_purchase_value,
        "total_purchases": total_purchases,
        "average_age": average_age,
        "female_percentage": female_percentage,
        "male_percentage": male_percentage,
        "most_common_payment_method": most_common_payment_method,
        "voucher_percentage": voucher_percentage,
        "newsletter_percentage": newsletter_percentage
    }
def create_email_body(metrics):
    payment_methods = {
        '0': 'Digital Wallets',
        '1': 'Card',
        '2': 'PayPal',
        '3': 'Other'
    }

    payment_method = payment_methods.get(
        str(metrics['most_common_payment_method']),
        'Unknown'
    )

    email_body = f"""
        ONLINE SHOP CUSTOMER SALES REPORT
        =================================

        CUSTOMER OVERVIEW
        -----------------
        Total customer records: {metrics['total_records']:,}
        Unique customers: {metrics['unique_customers']:,}
        Average customer age: {metrics['average_age']:.2f} years
        Female customers: {metrics['female_percentage']:.2f}%
        Male customers: {metrics['male_percentage']:.2f}%

        SALES PERFORMANCE
        -----------------
        Total revenue: ${metrics['total_revenue']:,.2f}
        Average purchase value: ${metrics['average_purchase_value']:,.2f}
        Total purchases: {metrics['total_purchases']:,}

        CUSTOMER BEHAVIOUR
        ------------------
        Most common payment method: {payment_method}
        Customers who used a voucher: {metrics['voucher_percentage']:.2f}%
        Customers subscribed to newsletter: {metrics['newsletter_percentage']:.2f}%
        """
    return dedent(email_body).strip()


def main():
    filename = input("Enter the name of the CSV file to validate: ")

    # Open and read CSV file
    try:
        with open(filename, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file)

            try:
                headers = next(reader)
            except StopIteration:
                print("Error: The CSV file is empty.")
                return

            if not headers:
                print("Error: The CSV file is empty.")
                return

            rows = list(reader)

            if not rows:
                print("Error: The CSV file contains headers but no customer records.")
                return
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return

    expected_headers = [
        "Customer_id",
        "Age",
        "Gender",
        "Revenue_Total",
        "N_Purchases",
        "Purchase_Date",
        "Purchase_Value",
        "Pay_Method",
        "Time_Spent",
        "Browser",
        "Newsletter",
        "Voucher"
    ]

    if not validate_headers(headers, expected_headers):
        print("Error: The CSV file has incorrect column headers.")
        print("Please select a file with the expected columns.")
        raise SystemExit

    expected_column_count = len(expected_headers)

    row_error = validate_row_lengths(rows, expected_column_count)

    if row_error is not None:
        row_number, actual_column_count = row_error
        print(
            f"Error: Row {row_number} has {actual_column_count} columns; "
            f"expected {expected_column_count}."
        )
        raise SystemExit

    print("Total customer records:", len(rows))

    errors = []
    seen_ids = set()
    missing_values = 0
    invalid_dates = []


    # check duplicate IDs and missing values
    for row in rows:

        # check duplicate customer IDs
        customer_id = row[0].strip()

        if customer_id in seen_ids:
            error = {
                "Customer_id": customer_id,
                "Column": "Customer_id",
                "Invalid_Value": customer_id,
                "Error": "Duplicate Customer ID"
            }
            errors.append(error)
        else:
            seen_ids.add(customer_id)


        # check missing values
        for index, value in enumerate(row):
            if value.strip() == "":
                missing_values += 1

                error = {
                    "Customer_id": row[0],
                    "Column": headers[index],
                    "Invalid_Value": value,
                    "Error": "Missing value"
                }
                errors.append(error)

        # validate Gender
        if row[2].strip() != "":
            if row[2].strip() not in ["0", "1"]:
                error = {
                    "Customer_id": row[0],
                    "Column": "Gender",
                    "Invalid_Value": row[2],
                    "Error": "Invalid Gender value."
                }
                errors.append(error)

        # validate Pay_Method
        if row[7].strip() != "":
            if row[7].strip() not in ["0", "1", "2", "3"]:
                error = {
                    "Customer_id": row[0],
                    "Column": "Pay_Method",
                    "Invalid_Value": row[7],
                    "Error": "Invalid Pay_Method value."
                }
                errors.append(error)

        #validate Browser
        if row[9].strip() != "":
            if row[9].strip() not in ["0", "1", "2", "3"]:
                error = {
                    "Customer_id": row[0],
                    "Column": "Browser",
                    "Invalid_Value": row[9],
                    "Error": "Invalid Browser value"
                }
                errors.append(error)

        #validating Newsletter
        if row[10].strip()!= "":
            if row[10].strip() not in ["0", "1"]:
                error = {
                    "Customer_id": row[0],
                    "Column": "Newsletter",
                    "Invalid_Value": row[10],
                    "Error": "Invalid Newsletter value"
                }
                errors.append(error)

        #validating Voucher
        if row[11].strip() != "":
            if row[11].strip() not in ["0", "1"]:
                error = {
                    "Customer_id": row[0],
                    "Column": "Voucher",
                    "Invalid_Value": row[11],
                    "Error": "Invalid Voucher value"
                }
                errors.append(error)

        # validating Age
        if row[1].strip() != "":
            try:
                age = int(row[1].strip())

            except ValueError:
                error = {
                    "Customer_id": row[0],
                    "Column": "Age",
                    "Invalid_Value": row[1],
                    "Error": "Age must be a number"
                }
                errors.append(error)

            else:
                if age < 16 or age > 100:
                    error = {
                        "Customer_id": row[0],
                        "Column": "Age",
                        "Invalid_Value": row[1],
                        "Error": "Age must be between 16 and 100"
                    }
                    errors.append(error)

        # validating Revenue_Total
        if row[3].strip() != "":
            try:
                revenue = float(row[3].strip())

            except ValueError:
                error = {
                    "Customer_id": row[0],
                    "Column": "Revenue_Total",
                    "Invalid_Value": row[3],
                    "Error": "Revenue_Total must be a number"
                }
                errors.append(error)

            else:
                if not math.isfinite(revenue):
                    error = {
                        "Customer_id": row[0],
                        "Column": "Revenue_Total",
                        "Invalid_Value": row[3],
                        "Error": "Revenue_Total must be a finite number"
                    }
                    errors.append(error)

                elif revenue < 0:
                    error = {
                        "Customer_id": row[0],
                        "Column": "Revenue_Total",
                        "Invalid_Value": row[3],
                        "Error": "Revenue_Total cannot be negative"
                    }
                    errors.append(error)

        # check Purchase_Value
        if row[6].strip()!= "":
            try:
                purchase_value = float(row[6].strip())

            except ValueError:
                error = {
                    "Customer_id": row[0],
                    "Column": "Purchase_Value",
                    "Invalid_Value": row[6],
                    "Error": "Purchase_Value must be a number"
                }
                errors.append(error)
            else:
                if not math.isfinite(purchase_value):
                    error = {
                        "Customer_id": row[0],
                        "Column": "Purchase_Value",
                        "Invalid_Value": row[6],
                        "Error": "Purchase_Value must be a finite number"
                    }
                    errors.append(error)

                elif purchase_value < 0:
                    error = {
                        "Customer_id": row[0],
                        "Column": "Purchase_Value",
                        "Invalid_Value": row[6],
                        "Error": "Purchase_Value cannot be negative"
                    }
                    errors.append(error)

        # validating N_Purchases
        if row[4].strip() != "":
            try:
                purchases = int(row[4].strip())

            except ValueError:
                error = {
                    "Customer_id": row[0],
                    "Column": "N_Purchases",
                    "Invalid_Value": row[4],
                    "Error": "N_Purchases must be a whole number"
                }
                errors.append(error)

            else:
                if purchases < 1:
                    error = {
                        "Customer_id": row[0],
                        "Column": "N_Purchases",
                        "Invalid_Value": row[4],
                        "Error": "N_Purchases must be at least 1"
                    }
                    errors.append(error)

        # time_spent
        if row[8].strip() != "":
            try:
                time_spent = int(row[8].strip())

            except ValueError:
                error = {
                    "Customer_id": row[0],
                    "Column": "Time_Spent",
                    "Invalid_Value": row[8],
                    "Error": "Time_Spent must be a whole number"
                }
                errors.append(error)

            else:
                if time_spent < 0:
                    error = {
                        "Customer_id": row[0],
                        "Column": "Time_Spent",
                        "Invalid_Value": row[8],
                        "Error": "Time_Spent cannot be negative"
                    }
                    errors.append(error)

        #purchase_date
        if row[5].strip() != "":
            try:
                date_value = row[5].strip()

                if not re.fullmatch(r"\d{2}\.\d{2}\.\d{2}", date_value):
                    raise ValueError("Incorrect date format")

                purchase_date = datetime.strptime(date_value, "%d.%m.%y")

                if purchase_date.date() > datetime.now().date():
                    error = {
                        "Customer_id": row[0],
                        "Column": "Purchase_Date",
                        "Invalid_Value": date_value,
                        "Error": "Purchase date cannot be in the future"
                    }
                    errors.append(error)
                    invalid_dates.append(error)

            except ValueError:
                error = {
                    "Customer_id": row[0],
                    "Column": "Purchase_Date",
                    "Invalid_Value": row[5],
                    "Error": "Invalid date"
                }

                errors.append(error)
                invalid_dates.append(error)

    print("Unique customer Ids:", len(seen_ids))
    print("Total missing values:", missing_values)
    print("Invalid date records:", len(invalid_dates))
    print("Total errors across all columns:", len(errors))


    # write errors to csv
    with open("errors.csv", "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["Customer_id", "Column", "Invalid_Value", "Error"])

        writer.writeheader()
        writer.writerows(errors)

    print("\nError report saved to errors.csv")
    print("Total errors recorded:", len(errors))

    if errors:
        print("\nPlease open errors.csv to review the errors.")
        print("Correct the invalid values in your original CSV file.")
        print("Save the corrected file before running validation again.")
    else:
        print("\nNo errors found. Your data has passed validation.")



    error_counts = {}

    for error in errors:
        column = error["Column"]

        if column not in error_counts:
            error_counts[column] = 0
        error_counts[column] += 1


    if errors:
        print("\nError Summary:")
        for column, count in error_counts.items():
            if count == 1:
                print(f"{column}: {count} error")
            else:
                print(f"{column}: {count} errors")
    else:
        print("\nError Summary: No errors found")
    if errors:
        return


    metrics = calculate_business_metrics(rows)
    email_body = create_email_body(metrics)
    email_subject = "Online Shop Customer Sales Report"

    recipient_email = input("Enter the recipient's email address: ")
    gmail_address = "brdatalab.tests@gmail.com"
    app_password = getpass("Enter your Gmail App Password: ")

    email = EmailMessage()
    email["Subject"] = email_subject
    email["From"] = f"Online Shop Sales Report (No Reply) <{gmail_address}>"
    email["To"] = recipient_email
    email.set_content(email_body)

    print("\n" + email_body)

    if not app_password:
        print("Email not sent: Gmail App Password is not configured.")
    else:
        context = ssl.create_default_context()

        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                server.login(gmail_address, app_password)
                server.send_message(email)
                print(f"\nEmail sent successfully to {recipient_email}!\n")

        except Exception as e:
            print(f"Failed to send email: {e}")



if __name__ == "__main__":
    main()


