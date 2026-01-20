#  Create an abstract class Vehicle with abstract methods start() and stop(). Implement: Subclasses Car and Bike with specific implementations.

from abc import ABC ,abstractmethod

class Vehicle:
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    def start(self):
        print("The car is starting.....")  

    def stop(self):
        print("The car is stopping....") 

class Bike(Vehicle):
    def start(self):
        print("The Bike is starting.....")  

    def stop(self):
        print("The Bike is stopping....") 


car=Car()
bike=Bike()        

x = ""

while x!="exit":
    print()
    print("------Main menu------")
    print("Car:")
    print("Bike:")
    print("Exit")
    print()
    x=input("Enter any one the option to continue:").lower()
    print()


    if x=="car":
        print("-----Car control-----")
        print(f"Choose one:\nStart\nStop")
        z=""
        z=input("Enter start or stop:").lower()
        if z=="start":
            car.start()
        elif z=="stop":
            car.stop()
        else:
            print("Invalid input")   

    elif x=="bike":
        print("-----Bike control-----")
        z=""
        z=input("Enter start or stop:").lower()
        print(f"Choose one:\nStart\nStop")
        if z=="start":
            bike.start()
        elif z=="stop":
            bike.stop()
        else:
            print("Invalid input")   