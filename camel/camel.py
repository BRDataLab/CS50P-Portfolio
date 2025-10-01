def main():
    camelcase = input("camelCase: ")
    snakecase = ""
    for c in camelcase:
        if c.isupper():
          snakecase += "_"+c.lower()
        else:
           snakecase+= c


    print("snakecase: ", snakecase)

main()
