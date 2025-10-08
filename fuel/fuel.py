def main():
    while True:
        try:
            frac = input("Fraction: ").split("/") # 1/2
            x = frac[0]
            y = frac[1]
            x = int(x)
        except ValueError:
            print(f"{x} is an invalid entry")

        try:
            y = int(y)
        except ValueError:
                print(f"{y} is an invalid entry")
        if y == 0:
            raise ZeroDivisionError ("Invalid denominator")
            pass
        if x > y:
            raise ValueError ("Enter a numerator greater than denominator")
        else:
            return x,y
