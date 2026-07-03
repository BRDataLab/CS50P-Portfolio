import sys
import csv
from tabulate import tabulate

menu_table = []

def main():
    menu = validate()
    create_table(menu)

def validate():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line agruements")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line agruements")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a csv")
    else:
        return sys.argv[1]


def create_table (menu):
    try:
        with open(menu, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                menu_table.append(row)
            #print(menu_table)
            print(tabulate(menu_table, headers="keys", tablefmt="grid"))



    except FileNotFoundError:
        sys.exit("File doesn't exist")

main()
