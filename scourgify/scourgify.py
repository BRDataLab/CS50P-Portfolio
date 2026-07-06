import sys
import csv

def main():
    source_name = validation()
    reformatting(source_name)

def validation():
    if len(sys.argv) < 3:
        sys.exit("Too few arguements")
    elif len(sys.argv) > 3:
        sys.exit("Too many arguements")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit("not a csv file")
    else:
        return sys.argv[1]

def reformatting(s):
    try:
        with open(s, "r") as source, open(sys.argv[2], "w") as target:
            reader = csv.DictReader(source)
            writer = csv.DictWriter(target, fieldnames=["first", "last", "house"] )
            writer.writeheader()

            for row in reader:
                last, first = row["name"].split(",")

                writer.writerow({"first":first.strip(), "last":last.strip(), "house": row["house"].strip()})

    except FileNotFoundError:
        sys.exit("File not found")

main()
