def main():
     percent = validate()

     if percent <=1 :
          print("E")
     elif percent >= 99 :
          print("F")
     else:
          print(f"{percent}%")

def validate():
    while True:
        try:
            frac = input("Fraction: ")
            x,y = frac.split("/")

            x = int(x)
            y = int(y)

            if x < 0  or y < 0:
                raise ValueError ("Enter a positive integer")
            if y == 0:
                raise ZeroDivisionError ("Invalid denominator")

            if x > y:
                raise ValueError ("Enter a numerator greater than denominator")

        except ValueError:
               print("Invalid entry. Provide a positive integer value")

        except ZeroDivisionError:
                print(f"{y} is an invalid entry")

        else:
            percent = round((x / y) * 100)
            return percent

main()















