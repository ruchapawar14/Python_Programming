class Arithmatic:
    def Addition(No1,No2):
        Ans = No1 + No2
        return Ans 

    def Substraction(No1,No2):
        Ans = No1 - No2
        return Ans 

aobj = Arithmatic()

print("Enter first number : ")
Value1 = int(input())

print("Enter second number : ")
Value2 = int(input())

# error : Ret = Addition(aobj,Value1,Value2)

Ret = aobj.Addition(Value1,Value2)     # error
print("Addition is : ",Ret)

Ret = aobj.Substraction(Value1,Value2)
print("Subtraction is : ",Ret)