def main():
    amount_due = 50

    while amount_due > 0:
        print(f"Amount Due: {amount_due}")
        value = int(input("Insert Coin: "))

        if value in [25, 10, 5]:
            amount_due -= value


    print(f"Change Owed: {abs(amount_due)}")

main()
cd
