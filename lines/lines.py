import sys
def main():
    try:
        validate_args()
        countlines()
    except FileNotFoundError:
        sys.exit("File doesn't exist")
    except ValueError:
        sys.exit()

def validate_args():
    if len(sys.argv) < 2:
        raise ValueError("too few command-line arguents")
    elif len(sys.argv) > 2:
        raise ValueError("too many command-line arguents")
    elif not sys.argv[1].endswith(".py"):
        raise ValueError("Not a Python file")

def countlines():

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

main()    
