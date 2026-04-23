# 1. Student
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Mening ismim {self.name}, yoshim {self.age}")


s = Student("Ali", 20)
s.introduce()


# 2. Car
class Car:
    def __init__(self, model, color):
        self.model = model
        self.color = color

    def info(self):
        print(f"Bu {self.model}, rangi {self.color}")


c = Car("Cobalt", "oq")
c.info()
