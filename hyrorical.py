class parent:
    def method1(self):
        print('parent')

class child1(parent):
    def method2(self):
        print('child1')

class child2(parent):
    def method3(self):
        print('child2')

obj1 = child1()

obj1.method1()
obj1.method2()

obj2 = child2()
obj2.method1()
obj2.method3()
