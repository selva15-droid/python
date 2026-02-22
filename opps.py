class Mobile:
    def __init__(self, name, color, price):
        self.name = name
        self.color = color
        self.price = price

    def display(self):
        print(f"Name  : {self.name}")
        print(f"Color : {self.color}")
        print(f"Price : {self.price}")

obj1 = Mobile("iPhone", "Blue", 40000)
obj1.display()
