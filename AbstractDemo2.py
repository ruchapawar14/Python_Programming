from abc import ABC,abstractmethod

class Base(ABC):
    @abstractmethod
    def Addition(self,No1,No2):                  # abstarct method
        pass

class Derived(Base):
    def Addition(self,No1,No2):                   # concrete method
        return No1 + No2


dobj = Derived()   
ret = dobj.Addition(10,11)

print("Addition is : ",ret)