def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not (2 <= len(s) <= 6):
        return False
    if not s[0:2].isalpha():
        return False

    first_num_index = None

    for i, c in enumerate(s):

        if not(c.isalpha() or c.isdigit()):
            return False
        if c.isdigit() and first_num_index is None:
            if c == "0":
                return False
            first_num_index = i

    if first_num_index is not None:
        if not s[first_num_index:].isdigit():
            return False

    return True

main()


