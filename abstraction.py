from abc import ABC, abstractmethod
class Template(ABC): # abstract base class / Template class

    @abstractmethod
    def show(self):
        pass

    def display(self):
        print("This is a template class")

class base(Template):
    def show(self):
        print("this is base class")

obj = base()
obj.show()
obj.display()

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

    def show(self):
        print("this is payment class")

class UPI(Payment):
    def pay(self,amount):
        self.amount = amount
        print(f"Amount done {self.amount}")

class Card(Payment):
    def pay(self,amount):
        self.amount = amount
        print(f"Payed by Card {self.amount}")

obj = UPI()
obj2 = Card()

obj2.pay(10000)
obj2.show()

obj.pay(1000)
obj.show()
