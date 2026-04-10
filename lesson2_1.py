# Class-attribute Vs. Object-attribute
class Student:
    # Class-attribute
    amount_of_students = 0

    # Object-attribute
    def __init__(self, height=160):
        self.height = height
        Student.amount_of_students += 1


    def __str__(self):
        return f"I am a student. My height is {self.height}"

eyluel = Student(height=167)
print(eyluel.amount_of_students)

rafael = Student(175)
print(rafael.amount_of_students)

daun = Student(140)
print(daun.amount_of_students)

print(eyluel.amount_of_students)

# print object
print(daun)



