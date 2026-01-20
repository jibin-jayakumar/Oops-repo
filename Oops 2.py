# 1. Create a Person class with attributes name and age.
#  Then, create an Employee class that inherits from Person and adds employee_id. Override the __init__ method in Employee using super().
class Person:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    
    def display(self):
        print("Personal details")
        print( f'Name :{self.name}\nAge :{self.age}\n ') 

class Employee(Person):
    def __init__(self, n, a,e):
        super().__init__(n,a)
        self.emply_id = e
       
    def display(self):
        print("-----Employee Details-----")
        print(f'Employ id :{self.emply_id}\nName :{self.name}\nAge :{self.age}\n') 

prn=Person("Alvin",26)  
prn.display()

eply=Employee("Alvin",26,"Em2391")    
eply.display()

