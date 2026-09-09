from validator_collection import validators, errors

try:
    input_email = input("What's your email address? ")
    validators.email(input_email)
    print("Valid")
except (errors.EmptyValueError, errors.InvalidEmailError):
    print("Invalid")
