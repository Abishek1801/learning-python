#Student Grade Tracker
class GradeTracker():
    def __init__(self, student_name):
        self.student_name = student_name
        self.subject_details = []
        self.total = 0

    def total_marks(self, subject_1, subject_2, subject_3):
        self.total = subject_1 + subject_2 + subject_3
        self.subject_details.append(self.total)
        print(f"The total marks of the {self.student_name} is {self.total}")

    def average_marks(self, subject_1, subject_2, subject_3):
        average_marks = (subject_1 + subject_2 + subject_3)/3
        print(f"The average marks of {self.student_name} is {average_marks}")

    def overall_grade(self):
        if self.total > 250:
            print(f"{self.student_name}'s Grade is A")
        elif self.total< 200:
            print(f"{self.student_name}'s Grade is B")
        elif self.total < 100:
            print(f"{self.student_name}'s Grade is C")
        elif self.total < 50:
            print(f"{self.student_name}'s Grade is F[Fail]")

    def class_topper(self):
        if len(self.subject_details) > 0:
            highest = max(self.subject_details)
            print(f"Highest marks achieved so far: {highest}")
            print(f"Class topper (based on this one entry): {self.student_name}")
        else:
            print("No data to determine topper yet.")

        

def main():
    print("Welcome Teacher!!")
    student_name = str(input("Enter the Student's name:"))
    report = GradeTracker(student_name)
    #students = {}

    while True:
        print("Choose from the below options:")
        print("1.Total Marks of the Student")
        print("2.Average Marks of the Student")
        print("3.Overall Grade of the Student")
        print("4.Who is the Class Topper?")
        print("5.EXIT")

        choice = int(input("Enter one choice from 1 - 4:"))

        if choice == 1:
            subject_1 = int(input("Enter the Maths marks:"))
            subject_2 = int(input("Enter the Science marks:"))
            subject_3 = int(input("Enter the Compter Science marks:"))
            report.total_marks(subject_1, subject_2, subject_3)
        elif choice == 2:
            subject_1 = int(input("Enter the Maths marks: "))
            subject_2 = int(input("Enter the Science marks: "))
            subject_3 = int(input("Enter the Computer Science marks: "))
            report.average_marks(subject_1, subject_2, subject_3)
        elif choice == 3:
            report.overall_grade()
        elif choice == 4:
            report.class_topper()
        elif choice == 5:
            print("Have a nice day, thank you!!")
            break
        else:
            print("Invalid choice. Choose between 1 - 5")

main()