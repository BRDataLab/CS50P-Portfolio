import sys
def main():

        validate_args()
        countlines()


def validate_args():
    if len(sys.argv) < 2:
        sys.exit("too few command-line arguents")
    elif len(sys.argv) > 2:
        sys.exit("too many command-line arguents")
    elif not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")

def countlines():
    try:
        with open(sys.argv[1]) as file:
            count= 0
            for line in file:
                row = line.strip()
                if not row:
                    continue
                elif row.startswith("#"):
                    continue
                else:
                    count+=1
            print(count)

    except FileNotFoundError:
        sys.exit("File doesn't exist")


main()
