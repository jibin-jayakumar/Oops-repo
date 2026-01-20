#  Create a Book class with attributes like title, author, and price. Add a method called apply_discount() 
# to reduce the price. Create a SpecialEditionBook class that inherits from Book and adds an attribute called 
# special_feature (e.g., autographed copy). Override the describe() method in both classes to display different messages.
print()
class Book:
    def __init__(self,t,a,p):
        self.title=t
        self.author=a
        self.price=p
        print("Enter the coupon to get a 15% off on regular book\n")

    def apply_discount(self,dis,x):
        if(x=="hawkins"):                                                       #hint: coupon code (hawkins)
            print("Coupon added succesfully")
            self.discont_amount=self.price*(dis/100)   
            self.price=self.price-self.discont_amount
            print("New price :",self.price)
            return self.price
        else:
            print("Please enter a valid coupon to get 15% off")
            print("wrong code")
            return self.price


    def display(self):
        print(f'Title: {self.title}\nAuthor: {self.author}\nPrice: {self.price}')

class SpeSpecialEditionBook (Book):
    def __init__(self,t,a,p,spcl,dtl): 
        super().__init__(t,a,p)
        self.special=spcl
        self.detailed=dtl
        print("\n--------The special edition--------- ")    

    def display(self):
        print(f'\nTitle: {self.title}\nAuthor: {self.author}\nPrice: {self.price}\nExclusive:{self.special}\nSpecial feature:{self.detailed}')     

the_book=Book("The Theory Of Everything","Sthephen Hawking",760)
the_book.display()


x=input("Enter the coupon code or press enter to view the special edition: ")
print("\nApplying 15% discount...")
new_price = the_book.apply_discount(15,x)
print(f"New price: {new_price}")


spcl_edt=SpeSpecialEditionBook("The Theory Of Everything","Sthephen Hawking",1200,"Autographed copy","Detailed formula Index\n")
spcl_edt.display()
