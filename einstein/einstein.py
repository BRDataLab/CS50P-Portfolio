
def main():
    m=int(input("m:")) #mass in kg assuming datatype of int
    result=round(EnergyCalc(m),0)
    print (f"E:{result} Joules")

def EnergyCalc(y,c=3*10**8):
    E = y * c**2
    return E

main()
