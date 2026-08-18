
class CustomModule:
    def greet(self, name):
        return "Hello, " + name

    def add(self, a, b):
        return a + b

module = CustomModule()

name = "Hardik"

print(module.greet(name))
print("Sum:", module.add(10, 20))