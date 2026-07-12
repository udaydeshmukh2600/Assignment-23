from multiprocessing import Pool
import os

def EvenSum(No):

    Sum = 0

    for i in range(2, No + 1, 2):
        Sum = Sum + i

    print("Process ID :", os.getpid())
    print("Input Number :", No)
    print("Sum of Even Numbers :", Sum)
    print()

    return Sum


def main():

    Size = int(input("Enter Number of Elements: "))

    Data = []

    for i in range(Size):
        Value = int(input("Enter Number: "))
        Data.append(Value)

    p = Pool()

    Result = p.map(EvenSum, Data)

    p.close()
    p.join()


if __name__ == "__main__":
    main()