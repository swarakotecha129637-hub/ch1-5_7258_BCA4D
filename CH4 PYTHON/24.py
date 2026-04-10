class Demo:
    def add(self, a=None, b=None, c=None):
        if a != None and b != None and c != None:
            return a + b + c
        elif a != None and b != None:
            return a + b
        else:
            return "Invalid input"

# Create object
obj = Demo()

print(obj.add(10, 20))
print(obj.add(10, 20, 30))
