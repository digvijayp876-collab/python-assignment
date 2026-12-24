""" Write a program which accepts one number and prints all odd numbers till that number."""

def FindOdd(No):
    
    for i in range(1,No+1):
        if (i % 2 == 1):

            print(i)



def main():
    No = int (input("Enter the Number:"))

    Ans = FindOdd(No)



if __name__ == "__main__":
    main()