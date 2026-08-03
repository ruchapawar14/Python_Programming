class Arithmatic:
    def __init__(self,A,B):               # first parameter self -> instance variable
        self.No1 = A
        self.No2 = B

    def Addition(self):                      
        Ans = self.No1 + self.No2
        return Ans 

    def Substraction(self):
        Ans = self.No1 - self.No2
        return Ans 


print("Enter first number : ")
Value1 = int(input())

print("Enter second number : ")
Value2 = int(input())

aobj = Arithmatic(Value1,Value2)

Ret = aobj.Addition()  
print("Addition is : ",Ret)

Ret = aobj.Substraction()
print("Subtraction is : ",Ret)