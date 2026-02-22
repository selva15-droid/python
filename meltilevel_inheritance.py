class gp:
    def method1(self):
        print('gf class')
class p(gp):
    def method2(self):
        print('p class')

class child(p):
    def method3(self):
        print('child class')

obj1 = child()
obj1.method1()
obj1.method2()
obj1.method3()
