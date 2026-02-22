'''
#single inhertence
class parent:
    def method1(self):
        print('hi')
class child(parent):
    def method2(self):
        print('hello')
obj1 = child()
obj1.method1()
obj1.method2()
'''
'''
#multiple Inhertance
class parent1:
    def method1(self):
        print('method1')
class parent2:
    def method3(self):
        print('method3')
class child(parent1,parent2):
    def method2(self):
        print('method2')
obj1 = child()
obj1.method1()
obj1.method2()
obj1.method3()
'''
class vehicle:
    def info(self): print('This is a vechile')
class car(vehicle):
    def carinfo(self):  print('This is a car')
obj1 = car()
obj1.carinfo()
obj1.info()
