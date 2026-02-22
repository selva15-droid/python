class parent:
    def display(self):
        print('parent')

class child(parent):
    def display(self):
        super().display()
        print('child')

x = child()
x.display()
