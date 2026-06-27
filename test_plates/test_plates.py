def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[0:2].isalpha():
        return False

    if not s.isalnum():
        return False

    numbers_started = False

    for c in s:
        if c.isdigit():
                
                if numbers_started == False and c == "0":
                    return False

                numbers_started = True

        elif numbers_started == True and c.isalpha():
            return False

    return True

if __name__ == "__main__":
    main()
