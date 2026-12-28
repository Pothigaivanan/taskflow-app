class Car:
    Number_of_wheels = 4

    def __init__(self,color):
        self.color = color
    def drive(self):
        print(f"The {self.color} is driving")
    def info(self):
        print(f"The car has {self.Number_of_wheels} wheels and is {self.color}")

a = Car("white")
a.drive()

c = Car.Number_of_wheels
print(Car.Number_of_wheels)
print(c)