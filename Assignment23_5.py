from multiprocessing import Pool
import math
import os

def Factorial(No):

    Ans = math.factorial(No)

    print("Process ID :", os.getpid())
    print("Input Number :", No)
    print("Factorial :", Ans)
    print()

    return Ans


def main():

    Size = int(input("Enter Number of Elements: "))

    Data = []

    for i in range(Size):
        Value = int(input("Enter Number: "))
        Data.append(Value)

    p = Pool()

    Result = p.map(Factorial, Data)

    p.close()
    p.join()


if __name__ == "__main__":
    main()