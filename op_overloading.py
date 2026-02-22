'''
class product:
    def __init__(self,name,price):
        self.name = name
        self.price = price
    def __add__(self,other):
        print('Addition')
        Total_price = (self.price+other.price)
        print('Total Price='Total_price)
p1 = product('A',2000)
p2 = product('B',3000)
'''
class circle:
    def sound(self):
        print('quak')

class square:
    def sound(self):
        print('meow')

class triangle:
    def sound(self):
        print('bow')
        
def draw_shape(shape):
x = draw()
draw.sound()
