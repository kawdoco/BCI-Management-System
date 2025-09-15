from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, empId, empName, empMail, emp_salary):
        self._empID = empId
        self._empName = empName
        self._empEmail = empMail
        self._empSalary = emp_salary

    @abstractmethod
    def get_salary(self):
        pass

    @abstractmethod
    def get_details(self):
        pass

    @abstractmethod
    def show_employee(self):
        pass

class BCIEmployee(Employee):
    def __init__(self, empId, empName, empMail, emp_salary):
        super().__init__(empId, empName, empMail, emp_salary)

    def get_salary(self):
        return self._empSalary

    def get_details(self):
        return {
            "ID": self._empID,
            "Name": self._empName,
            "Email": self._empEmail,
            "Salary": self._empSalary
        }

    def show_employee(self):
        print(f"Employee ID: {self._empID}, Name: {self._empName}, Email: {self._empEmail}, Salary: {self._empSalary}")


class SalaryEmployee(BCIEmployee):
    def get_details(self):
        return super().get_details()

    def show_employee(self):
        super().show_employee()


class CommisionBasedEmployee(BCIEmployee):
    def __init__(self, empId, empName, empMail, emp_salary, commission):
        super().__init__(empId, empName, empMail, emp_salary)
        self._commission = commission

    def calculate_salary(self):
        return self.get_salary() + self._commission

    def get_details(self):
        details = super().get_details()
        details["Commission"] = self._commission
        details["Total Salary"] = self.calculate_salary()
        return details

    def show_employee(self):
        super().show_employee()
        print(f"Commission: {self._commission}")
        print(f"Total Salary: {self.calculate_salary()}")


class PartTimeEmployee(BCIEmployee):
    def __init__(self, empId, empName, empMail, emp_salary, hours_worked, hourly_rate):
        super().__init__(empId, empName, empMail, emp_salary)
        self._hoursWorked = hours_worked
        self._hourlyRate = hourly_rate

    def calculate_salary(self):
        return self._hoursWorked * self._hourlyRate

    def get_details(self):
        details = super().get_details()
        details["Hours Worked"] = self._hoursWorked
        details["Hourly Rate"] = self._hourlyRate
        details["Total Salary"] = self.calculate_salary()
        return details

    def show_employee(self):
        super().show_employee()
        print(f"Hours Worked: {self._hoursWorked}")
        print(f"Hourly Rate: {self._hourlyRate}")
        print(f"Total Salary: {self.calculate_salary()}")

class Lecturer(SalaryEmployee):
    def __init__(self, empId, empName, empMail, emp_salary, empFaculty, empSubject):
        super().__init__(empId, empName, empMail, emp_salary)
        self._faculty = empFaculty
        self._subject = empSubject
        self._tutorials = []
        self._exams = {}
        self._marks = {}

    def add_tutorial(self, tutorial_title):
        self._tutorials.append(tutorial_title)
        print(f"Tutorial '{tutorial_title}' added for subject '{self._subject}'.")

    def upload_exam(self, exam_name, max_marks):
        self._exams[exam_name] = max_marks
        print(f"Exam '{exam_name}' uploaded with max marks {max_marks}.")

    def upload_marks(self, student_id, exam_name, marks):
        if exam_name not in self._exams:
            print(f"Exam '{exam_name}' does not exist. Please upload the exam first.")
            return
        if student_id not in self._marks:
            self._marks[student_id] = {}
        self._marks[student_id][exam_name] = marks
        print(f"Marks for student '{student_id}' in exam '{exam_name}' uploaded successfully.")

    def view_academic_progress(self):
        print(f"\n=== Academic Progress for Subject: {self._subject} ===")
        if not self._marks:
            print("No marks available.")
            return

        for student_id, exams in self._marks.items():
            print(f"\nStudent ID: {student_id}")
            total_score = 0
            total_possible = 0
            for exam, score in exams.items():
                max_marks = self._exams.get(exam, 0)
                total_score += score
                total_possible += max_marks
                print(f"  {exam}: {score}/{max_marks}")
            percentage = (total_score / total_possible * 100) if total_possible > 0 else 0
            print(f"  Total: {total_score}/{total_possible} ({percentage:.2f}%)")

    def get_details(self):
        details = super().get_details()
        details["Faculty"] = self._faculty
        details["Subject"] = self._subject
        details["Tutorials"] = self._tutorials
        return details

    def show_employee(self):
        super().show_employee()
        print(f"Faculty: {self._faculty}")
        print(f"Subject: {self._subject}")
        print(f"Tutorials: {', '.join(self._tutorials) if self._tutorials else 'None'}")

class Cordinator(SalaryEmployee):
    def __init__(self, empId, empName, empMail, emp_salary, commission):
        super().__init__(empId, empName, empMail, emp_salary)
        self._commission = commission

    def calculate_salary(self):
        return self.get_salary() + self._commission

    def get_details(self):
        details = super().get_details()
        details["Commission"] = self._commission
        details["Total Salary"] = self.calculate_salary()
        return details

    def show_employee(self):
        super().show_employee()
        print(f"Commission: {self._commission}")
        print(f"Total Salary: {self.calculate_salary()}")


class Cleaner(PartTimeEmployee):
    def get_details(self):
        return super().get_details()

    def show_employee(self):
        super().show_employee()


class Librarian(SalaryEmployee):
    def __init__(self, empId, empName, empMail, emp_salary, department):
        super().__init__(empId, empName, empMail, emp_salary)
        self._department = department

    def get_details(self):
        details = super().get_details()
        details["Department"] = self._department
        return details

    def show_employee(self):
        super().show_employee()
        print(f"Department: {self._department}")


class Security(PartTimeEmployee):
    def __init__(self, empId, empName, empMail, emp_salary, hours_worked, hourly_rate, shift):
        super().__init__(empId, empName, empMail, emp_salary, hours_worked, hourly_rate)
        self._shift = shift

    def get_details(self):
        details = super().get_details()
        details["Shift"] = self._shift
        return details

    def show_employee(self):
        super().show_employee()
        print(f"Shift: {self._shift}")

users = {
    "cordi001": "cordipass",
    "lib001": "libpass",
    "clean001": "cleanpass",
    "sec001": "secpass",
    "lec001": "lecpass"
}

def lecturer_menu(lecturer):
    while True:
        print("\n=== Lecturer Dashboard ===")
        print("1. View Profile")
        print("2. Add Tutorial")
        print("3. Upload Exam")
        print("4. Upload Marks")
        print("5. View Academic Progress of Students")
        print("6. Logout")

        choice = input("Select an option: ")

        if choice == "1":
            lecturer.show_employee()
        elif choice == "2":
            title = input("Enter tutorial title: ")
            lecturer.add_tutorial(title)
        elif choice == "3":
            exam_name = input("Enter exam name: ")
            try:
                max_marks = int(input("Enter maximum marks: "))
                lecturer.upload_exam(exam_name, max_marks)
            except ValueError:
                print("Invalid input. Max marks must be a number.")
        elif choice == "4":
            student_id = input("Enter student ID: ")
            exam_name = input("Enter exam name: ")
            try:
                marks = int(input("Enter marks obtained: "))
                lecturer.upload_marks(student_id, exam_name, marks)
            except ValueError:
                print("Invalid input. Marks must be a number.")
        elif choice == "5":
            lecturer.view_academic_progress()
        elif choice == "6":
            print("Logging out...")
            break
        else:
            print("Invalid choice. Try again.")

def login():
    print("\n=== Welcome to Employee Login System ===")
    emp_type = input("Are you an 'Academic' or 'Non-Academic' employee? ").strip().lower()

    if emp_type == "academic":
        lecturer_id = input("Enter Lecturer ID: ")
        password = input("Enter Password: ")
        if users.get(lecturer_id) == password:
            print("Login successful. Redirecting to Academic Dashboard...")
            lecturer = Lecturer(lecturer_id, "Alice", "alice@uni.edu", 7000, "Engineering", "AI")
            lecturer_menu(lecturer)
        else:
            print("Invalid credentials.")

    elif emp_type == "non-academic":
        print("Select your role:")
        print("1. Cordinator")
        print("2. Librarian")
        print("3. Cleaner")
        print("4. Security")
        role = input("Enter the number (1-4): ").strip()

        role_map = {
            "1": "Cordinator",
            "2": "Librarian",
            "3": "Cleaner",
            "4": "Security"
        }

        selected_role = role_map.get(role)

        if selected_role:
            emp_id = input(f"Enter {selected_role} Employee ID: ")
            password = input("Enter Password: ")
            if users.get(emp_id) == password:
                print(f"Login successful. Welcome, {selected_role}!")

                if selected_role == "Cordinator":
                    admin = Cordinator(emp_id, "AdminUser", "admin@company.com", 9000, 500)
                    admin.show_employee()

                elif selected_role == "Librarian":
                    librarian = Librarian(emp_id, "Linda", "linda@library.com", 6000, "Central Library")
                    librarian.show_employee()

                elif selected_role == "Cleaner":
                    cleaner = Cleaner(emp_id, "David", "david@clean.edu", 0, 30, 15)
                    cleaner.show_employee()

                elif selected_role == "Security":
                    security = Security(emp_id, "Evan", "evan@security.com", 0, 40, 12, "Night")
                    security.show_employee()
            else:
                print("Invalid credentials.")
        else:
            print("Invalid role selected.")
    else:
        print("Invalid employee type. Please enter 'Academic' or 'Non-Academic'.")

if __name__ == "__main__":
    login()
