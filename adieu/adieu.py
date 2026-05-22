import inflect
p = inflect.engine()

list =[]

while True:
    try:
        name = input("Name: ")
        list.append(name)
        continue


    except EOFError:
        break

if len(list) > 1:
    print("\n 
    print("\n Adieu, adieu, to", end=" ")
    #print("Adieu, adieu, to", p.join((list)))

else:
    for name in list:
        print("Adieu, adieu, to", name)
