# this is an example of dependency where one class depends on the another

class Printer:
    def print_text(self, text: str):
        print(f"[Printer] {text}")

class ReporterGenerator:
    def generate(self, printer: Printer):
        report = "Sales Report: Profit: $5000"
        # ReportGenerator DEPENDS on printer
        printer.print_text(report)


# p = Printer()
# rg = ReporterGenerator()
#
# rg.generate(p)


####################################################################################################################
# Aggregation
# (weak has-a relationship)


class Student:
    def __init__(self, name):
        self.name = name

class School:
    def __init__(self, name: str):
        self.name = name
        self.students = []

    def add_students(self, students:Student):
        self.students.append(students)

s1 = School("Alice")
s2 = School("Bob")

school = School("Columbus North High School")
school.add_students(s1)
school.add_students(s2)

print(school.students[0].name)

# If the school is deleted, Alice and Bob can still exist as Student objects.
# This is aggregation.

# Composition

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower


class Car:
    def __init__(self, brand):
        self.brand = brand
        self.engine = Engine(150)  # Composition: car creates its engine

car = Car("Toyota")
print(car.engine.horsepower)  # 150

"""
Car has-a Engine.
The Engine is created when the Car is created, and if the Car is destroyed, the Engine goes with it.
This is composition.
"""
####################################################################################################################
