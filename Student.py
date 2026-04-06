import sys
sys.stdout.reconfigure(encoding='utf-8')

class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def __str__(self):
        return f"User | Name: {self.name} | Age: {self.age} | Email: {self.email}"


class Student(User):
    def __init__(self, name, age, email, student_id, course):
        super().__init__(name, age, email)
        self.student_id = student_id
        self.course = course

    def __str__(self):
        return (f"Student | Name: {self.name} | ID: {self.student_id} "
                f"| Course: {self.course} | Email: {self.email}")


class HostelStudent(Student):
    fee_per_month = 5000

    def __init__(self, name, age, email, student_id, course):
        super().__init__(name, age, email, student_id, course)
        self.room_number = None
        self.months = 0

    def assign_room(self, room_number):         # ← must be inside class
        self.room_number = room_number
        print(f"Room {room_number} assigned to {self.name}!")

    def calculate_fee(self, months):            # ← must be inside class
        self.months = months
        total = self.fee_per_month * months
        print(f"Fee for {self.name} | {months} months x {self.fee_per_month} = {total} PKR")
        return total

    def __str__(self):
        room = self.room_number if self.room_number else "Not assigned"
        return (f"HostelStudent | Name: {self.name} | ID: {self.student_id} "
                f"| Course: {self.course} | Room: {room}")


# ── Test ──
u1 = User("Admin", 35, "admin@uni.com")
s1 = Student("Ali", 20, "ali@uni.com", "STU-101", "CS")
h1 = HostelStudent("Sara", 22, "sara@uni.com", "STU-202", "SE")

print(u1)
print(s1)
print(h1)

print()

h1.assign_room(204)
h1.calculate_fee(6)

print()
print(h1)