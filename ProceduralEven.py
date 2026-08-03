def CheckEven(No):                         # helper function 
    if(No % 2 == 0):
        print("Its even number")           # against the rule to print in helper function 
    else:
        print("Its odd number")
    
def main():
    Value = int(input("Enter number : "))  

    CheckEven(Value)

if __name__ == "__main__":
    main()