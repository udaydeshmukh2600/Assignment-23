from multiprocessing import Pool
import os

def OddCount(No):

    Count = 0

    for i in range(1, No + 1, 2):
        Count = Count + 1

    print("Process ID :", os.getpid())
    print("Input Number :", No)
    print("Odd Number Count :", Count)
    print()

    return Count


def main():

    Size = int(input("Enter Number of Elements: "))

    Data = []

    for i in range(Size):
        Value = int(input("Enter Number: "))
        Data.append(Value)

    p = Pool()

    Result = p.map(OddCount, Data)

    p.close()
    p.join()


if __name__ == "__main__":
    main()