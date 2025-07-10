math=input("Expression: ").strip()
x= round(float(math.split(" ")[0]),1)
y= math.split(" ")[1]
z= round(float(math.split(" ")[2]),1)

if y == "+":
    print (x + z)
elif y == "-":
    print (x - z)
elif y == "*":
    print (x * z)
elif y == "/":
    if z == 0:
        print("Error: Division by zero")
    else:
        print (x / z)
else:
    print("Error: Invalid operator")
