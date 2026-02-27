#Q1

name="Lenny"
age=18
city="Nairobi"
print(f"Hello,my name is {name}.I am {age} years old and reside in {city} city.")

#Q2

students=["John","Mary","Peter"]
print(students)
students.append("Grace")
print(students)
students.insert(0,"Ali")
print(students)
students.remove("Peter")
print(students)

#Q3

for numbers in range(11):
    print(numbers)

#Q4

prices=[150,450,800,250,1200,99]

for price in prices:
    if price<=500:
        print("Affordable")
    else:
        print("Expensive")

#Q5

def greet(name):
    print(f"Hello,{name}!Welcome to Python.")

greet("Lenny")

#Q6

def calculate_total(a,b):
    return a+b

result = calculate_total(3, 5)
print(result)

#Q7

class Phone:
    screen = "6 inch"

    def call(self):
        print("Calling...")

my_phone = Phone()
print(my_phone.screen)
my_phone.call()

#Q8

class Student:
    def __init__(self,name,grade):
        self.name=name
        self.grade=grade
    def introduce(self):
        print(f"Hi,I am {self.name} and my grade is {self.grade}")

Student1=Student("James","A")
Student1.introduce()
Student2=Student("Lenny","A-")
Student2.introduce()

#Q9

class Staff:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def show_details(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

class Doctor(Staff):
    def treat_patient(self):
        print(f"{self.name} is treating a patient.")

class Nurse(Staff):
    def assist_doctor(self):
        print(f"{self.name} is assisting the doctor.")

Doc=Doctor("Lenny",500000)
Doc.treat_patient()
Doc.show_details()
Assist=Nurse("Grace",450000)
Assist.show_details()
Assist.assist_doctor()




        
        

