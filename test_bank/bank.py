def main():
    greet = input("Enter a greeting: ")
    amount = value(greet)
      print(f"${value(amount)}")

def value(greeting):
    greeting = greeting.lower()
    if greeting.startswith("hello"):
        return"$0"
    elif greeting.startswith("h"):
        return"$20"
    else:
        return"$100"

if __name__ == "__main__":
    main()
