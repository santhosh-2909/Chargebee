# Day-2_OOP.py — Object-Oriented Programming
# Chargebee Python Training

# ============================================================
# 1. Class & Object Basics
# ============================================================
print("=== Class & Object ===")

class Person:
    # Class variable (shared by all instances)
    species = "Human"

    def __init__(self, name, age, email):
        # Instance variables
        self.name = name
        self.age = age
        self.email = email

    def introduce(self):
        return f"Hi, I'm {self.name}, {self.age} years old."

    def __str__(self):
        return f"Person(name={self.name}, age={self.age})"

    def __repr__(self):
        return f"Person('{self.name}', {self.age}, '{self.email}')"

p1 = Person("Nidisha", 21, "nidisha@example.com")
p2 = Person("Aditya", 25, "aditya@example.com")

print(p1.introduce())
print(p2.introduce())
print(f"Species: {Person.species}")
print(str(p1))

# ============================================================
# 2. Inheritance
# ============================================================
print("\n=== Inheritance ===")

class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def __str__(self):
        return f"Animal({self.name})"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Woof")
        self.breed = breed

    def fetch(self, item="ball"):
        return f"{self.name} fetches the {item}!"

    def speak(self):
        return f"{self.name} barks: Woof Woof!"

class Cat(Animal):
    def __init__(self, name, indoor=True):
        super().__init__(name, "Meow")
        self.indoor = indoor

    def speak(self):
        return f"{self.name} purrs: Meow~"

    def is_indoor(self):
        return "Indoor cat" if self.indoor else "Outdoor cat"

class GuideDog(Dog):
    def __init__(self, name, breed, owner):
        super().__init__(name, breed)
        self.owner = owner

    def guide(self):
        return f"{self.name} is guiding {self.owner} safely."

dog = Dog("Buddy", "Labrador")
cat = Cat("Whiskers")
guide = GuideDog("Max", "German Shepherd", "Nidisha")

print(dog.speak())
print(dog.fetch("stick"))
print(cat.speak())
print(cat.is_indoor())
print(guide.guide())
print(guide.speak())  # Inherits from Dog

# ============================================================
# 3. Encapsulation
# ============================================================
print("\n=== Encapsulation ===")

class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.__balance = balance          # Private attribute
        self.__transaction_history = []   # Private list

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.__transaction_history.append(f"Deposited: ₹{amount}")
            return f"Deposited ₹{amount}. New balance: ₹{self.__balance}"
        return "Invalid amount!"

    def withdraw(self, amount):
        if amount > self.__balance:
            return "Insufficient funds!"
        if amount <= 0:
            return "Invalid amount!"
        self.__balance -= amount
        self.__transaction_history.append(f"Withdrawn: ₹{amount}")
        return f"Withdrawn ₹{amount}. Remaining: ₹{self.__balance}"

    def get_balance(self):
        return self.__balance

    def get_history(self):
        return self.__transaction_history

    def __str__(self):
        return f"Account({self.account_holder}, Balance: ₹{self.__balance})"

acc = BankAccount("Nidisha", 5000)
print(acc)
print(acc.deposit(2000))
print(acc.withdraw(1500))
print(acc.withdraw(10000))
print(f"Balance: ₹{acc.get_balance()}")
print("History:", acc.get_history())

# ============================================================
# 4. Polymorphism
# ============================================================
print("\n=== Polymorphism ===")

class Shape:
    def __init__(self, color="white"):
        self.color = color

    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

    def perimeter(self):
        raise NotImplementedError("Subclasses must implement perimeter()")

    def describe(self):
        return f"{self.__class__.__name__}: Area={self.area():.2f}, Perimeter={self.perimeter():.2f}"

class Circle(Shape):
    def __init__(self, radius, color="white"):
        super().__init__(color)
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2

    def perimeter(self):
        import math
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    def __init__(self, width, height, color="white"):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Triangle(Shape):
    def __init__(self, a, b, c, color="white"):
        super().__init__(color)
        self.a, self.b, self.c = a, b, c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5

    def perimeter(self):
        return self.a + self.b + self.c

shapes = [Circle(7), Rectangle(5, 10), Triangle(3, 4, 5)]
for shape in shapes:
    print(f"  {shape.describe()}")

# ============================================================
# 5. Abstraction (Abstract Base Classes)
# ============================================================
print("\n=== Abstraction ===")
from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    @abstractmethod
    def fuel_type(self):
        pass

    @abstractmethod
    def max_range(self):
        pass

    def info(self):
        return f"{self.brand} — Fuel: {self.fuel_type()}, Range: {self.max_range()} km"

class ElectricCar(Vehicle):
    def fuel_type(self):
        return "Electric"

    def max_range(self):
        return 400

class PetrolBike(Vehicle):
    def fuel_type(self):
        return "Petrol"

    def max_range(self):
        return 300

vehicles = [ElectricCar("Tesla", 200), PetrolBike("Royal Enfield", 120)]
for v in vehicles:
    print(f"  {v.info()}")

# ============================================================
# 6. Magic / Dunder Methods
# ============================================================
print("\n=== Magic Methods ===")

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"Student({self.name}, Marks: {self.marks})"

    def __repr__(self):
        return f"Student('{self.name}', {self.marks})"

    def __len__(self):
        return len(self.marks)

    def __add__(self, other):
        combined = Student(
            f"{self.name} & {other.name}",
            self.marks + other.marks
        )
        return combined

    def __gt__(self, other):
        return sum(self.marks) > sum(other.marks)

    def average(self):
        return sum(self.marks) / len(self.marks)

s1 = Student("Nidisha", [85, 90, 78])
s2 = Student("Aditya", [80, 88, 92])

print(s1)
print(f"Number of subjects: {len(s1)}")
print(f"Average of s1: {s1.average():.2f}")
combined = s1 + s2
print(combined)
print(f"s1 scored higher: {s1 > s2}")

print("\n✅ Day 2 Complete!")
