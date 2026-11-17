# Online Shop Customer Sales Report

#### Video Demo: https://youtu.be/XCqyysc4AB8

#### Description:

## Project Overview

The Online Shop Customer Sales Report is a Python program designed to validate customer sales data stored in a CSV file, identify data quality issues and generate a business performance report.

The program processes customer purchase records, checks the data for errors and produces an error report when invalid or missing values are detected. If the data passes validation, the program calculates key business metrics and generates an email report containing an overview of customer demographics, sales performance and customer behaviour.

The project demonstrates how Python can be used to automate data validation, data processing and business reporting.

## Project Motivation
I chose this project because it aligns with my previous work experience, where I worked with data ingestion, validation and loading data into a data warehouse.

I wanted to apply the Python skills I developed throughout CS50P to a practical data-related project. This project has allowed me to build on my previous experience, strengthen my Python skills and develop capabilities that will be valuable in my future career.

## Program Features

The program includes several features designed to improve data quality and automate business reporting.

### 1. CSV File Handling

The user is prompted to enter the name of a CSV file. The program opens and reads the file, checks that it contains the expected column headers and verifies that customer records are present. It also handles missing files, empty files and files containing headers but no customer records.

### 2. Data Validation

The program checks customer records for a range of data quality issues, including:
- Duplicate customer IDs
- Missing values
- Invalid categorical values, such as gender, payment method and browser codes
- Invalid numeric values, including age, revenue, purchase value and number of purchases
- Incorrect date formats, impossible dates and future purchase dates

### 3. Error Reporting

When validation errors are detected, the program generates an errors.csv file containing the affected customer ID, column name, invalid value and description of the error.

It also displays a summary of the errors in the terminal. The program stops processing the data for business reporting if validation errors are found.

### 4. Business Metrics and Reporting

If the CSV file passes all validation checks, the program calculates a range of business metrics to provide an overview of customer activity and sales performance. These include total customer records, unique customers, average customer age, the percentage of male and female customers, total revenue, average purchase value and total purchases.

The program also identifies the most common payment method and calculates the percentage of customers who used a voucher or subscribed to the newsletter.

The results are formatted into a readable email report. The user enters the recipient's email address and Gmail App Password when prompted. The program then sends the report using Gmail's secure SMTP connection. The App Password is entered securely at runtime using Python's getpass() function, rather than being stored in the source code.

## How to Run the Program

To run the program, Python must be installed on the computer. The project files, including project.py, test_project.py, the CSV input files and requirements.txt should be saved in the same folder.

Run the program from the terminal using:
python project.py

The user is prompted to enter the CSV filename. If the data passes validation, the program then requests the recipient's email address and Gmail App Password. The program generates an error report or sends the business metrics email, depending on the validation results.

## Testing

The project includes a test_project.py file containing automated tests written using pytest.

The tests cover four functions: validate_headers(), validate_row_lengths(), calculate_business_metrics() and create_email_body().

Both valid and invalid scenarios are tested where applicable, including incorrect CSV headers and inconsistent row lengths. The business metrics and email formatting tests also check that the expected calculations and report content are produced.

All six tests pass successfully.

## Dependencies

The project uses Python's standard library for CSV processing, data validation, calculations and email functionality.

Pytest is the only external package required. It is listed in requirements.txt and can be installed using:

pip install -r requirements.txt
