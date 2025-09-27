🐍 Python OOPs (Object-Oriented Programming) – Complete Guide
🔹 1. What is OOP?

Object-Oriented Programming (OOP) is a programming paradigm that organizes code into objects (instances of classes), making it modular, reusable, and easier to maintain.

🔹 2. Pillars of OOP
2.1 Class & Object

Class → Blueprint/template for creating objects.

Object → Instance of a class.

class Car:
    def __init__(self, brand, model):
        self.brand = brand   # attributes
        self.model = model

    def show(self):          # method
        print(f"{self.brand} {self.model}")

# Object creation
c1 = Car("Tata", "Safari")
c1.show()   # Tata Safari

2.2 Encapsulation

Wrapping data (attributes) and methods (functions) inside a class.

Achieved using access modifiers:

Public (self.name)

Protected (self._name)

Private (self.__name)

class Student:
    def __init__(self, name, marks):
        self.__name = name   # private
        self._marks = marks  # protected

    def get_name(self):      # getter
        return self.__name

    def set_name(self, new_name):  # setter
        self.__name = new_name

2.3 Inheritance

Acquiring properties and behaviors from another class.

Promotes code reusability.

Types:

Single Inheritance

Multiple Inheritance

Multilevel Inheritance

Hierarchical Inheritance

Hybrid Inheritance

class Vehicle:
    def __init__(self, brand):
        self.brand = brand

class Car(Vehicle):   # Inherits Vehicle
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

c1 = Car("Tata", "Nexon")
print(c1.brand, c1.model)  # Tata Nexon

2.4 Polymorphism

One name, multiple forms.

Achieved via:

Method Overloading (not direct in Python, achieved via default args/*args)

Method Overriding (in child class)

Operator Overloading

# Method Overriding
class Animal:
    def sound(self):
        print("Some sound")

class Dog(Animal):
    def sound(self):   # overriding
        print("Bark")

d = Dog()
d.sound()   # Bark

# Operator Overloading
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __add__(self, other):  # + operator overloaded
        return Point(self.x + other.x, self.y + other.y)

p1 = Point(1,2); p2 = Point(3,4)
p3 = p1 + p2
print(p3.x, p3.y)  # 4 6

2.5 Abstraction

Hiding implementation details, showing only necessary features.

Achieved using ABC (Abstract Base Classes) with abc module.

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car started")

c = Car()
c.start()

🔹 3. Important OOP Keywords in Python
self

Refers to the current object instance.

Must be first parameter in instance methods.

@staticmethod

Belongs to a class, not its objects.

No self parameter.

class Math:
    @staticmethod
    def add(a, b):
        return a + b

print(Math.add(2,3))  # 5

@classmethod

Takes cls as first parameter (refers to class).

Used to modify class-level attributes.

class Student:
    school = "NIT"

    @classmethod
    def get_school(cls):
        return cls.school

@property (getter/setter)

Makes methods act like attributes.

class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        self._radius = value

c = Circle(5)
print(c.radius)   # calls getter
c.radius = 10     # calls setter

🔹 4. Access Specifiers

Public → self.var

Protected → self._var

Private → self.__var

🔹 5. What’s Allowed & Not Allowed

✔️ Multiple Inheritance is allowed.
❌ Method Overloading (like Java/C++) is not natively supported (but can be simulated).
✔️ Operator Overloading is allowed via special methods (__add__, __str__, etc.).
✔️ Abstract Classes are allowed via abc module.
❌ Interfaces (like Java) don’t exist; abstract classes are used instead.

🔹 6. Interview Questions (with Answers)

Q1. Difference between @staticmethod and @classmethod?

staticmethod → no access to class or instance (self, cls).

classmethod → access to class-level data via cls.

Q2. What is the difference between abstraction and encapsulation?

Encapsulation → Data hiding (restricting direct access).

Abstraction → Implementation hiding (show only required details).

Q3. Can Python support multiple inheritance?
Yes, Python supports multiple inheritance. Method Resolution Order (MRO) is used to resolve conflicts.

Q4. What is the difference between is and ==?

is → identity (checks if both refer to same object).

== → equality (checks value).

Q5. How is polymorphism achieved in Python?
Through method overriding, duck typing, and operator overloading.

🔹 7. Summary Diagram
Class → Blueprint
Object → Instance of Class
Encapsulation → Data hiding
Inheritance → Reuse properties
Polymorphism → Many forms (overriding/overloading)
Abstraction → Hide details


✅ This .md file is structured enough for revision + interviews.

👉 Do you want me to also make a visual class diagram example in Python (UML style) to show relations between Car, ElectricCar, etc. for better understanding