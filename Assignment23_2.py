from multiprocessing import Pool
import os

def OddSum(No):

    Sum = 0

    for i in range(1, No + 1, 2):
        Sum = Sum + i

    print("Process ID :", os.getpid())
    print("Input Number :", No)
    print("Sum of Odd Numbers :", Sum)
    print()

    return Sum


def main():

    Size = int(input("Enter Number of Elements: "))

    Data = []

    for i in range(Size):
        Value = int(input("Enter Number: "))
        Data.append(Value)

    p = Pool()

    Result = p.map(OddSum, Data)

    p.close()
    p.join()


if __name__ == "__main__":
    main()