from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, empID, empName, empSalary):
        self.empID = empID
        self.empName = empName
        self.empSalary = float(empSalary)

    @abstractmethod
    def showEmp(self):
        pass

class SalaryEmployee(Employee):
    def __init__(self, empID, empName, empSalary):
        super().__init__(empID, empName, empSalary)

    def showEmp(self):
        pass


class BCILectures(SalaryEmploye):
    def __init__(self, empID, empName, empSalary, subject):
        super().__init__(empID, empName, empSalary)
        self.subject = subject
        
class Lectures(SalaryEmployee):
    def __init__(self, empID, empName, empSalary, subject):
        super().__init__(empID, empName, empSalary)
        self.subject = subject

    def showEmp(self):
        super().showEmp()
        print(f"Employee ID: {self.empID}, Name: {self.empName}, Salary: Rs.{self.empSalary}, Subject: {self.subject}")

class BCIAdministrators(SalaryEmployee):
    def __init__(self, empID, empName, empSalary):
        super().__init__(empID, empName, empSalary)
        
class Administrators(SalaryEmployee):
    def __init__(self, empID, empName, empSalary):
        super().__init__(empID, empName, empSalary)

    def showEmp(self):
        super().showEmp()
        print(f"Employee ID: {self.empID}, Name: {self.empName}, Salary: Rs.{self.empSalary}")

class CommisionBasedEmployee(Employee):
    def __init__(self, empID, empName, empSalary, emp_commission):
        super().__init__(empID, empName, empSalary)
        self.emp_commission = float(emp_commission)

class BCIMarketing(CommisionBasedEmployee):
    def __init__(self, empID, empName, empSalary, emp_commission):
        super().__init__(empID, empName, empSalary, emp_commission)
        self.emp_commission = float(emp_commission)
        
class Marketing(CommisionBasedEmployee):
    def __init__(self, empID, empName, empSalary, emp_commission):
        super().__init__(empID, empName, empSalary, emp_commission)
        self.emp_commission = float(emp_commission)

    def showEmp(self):
        super().showEmp()
        print(f"Employee ID: {self.empID}, Name: {self.empName}, Salary: Rs.{self.empSalary}, Commission: Rs.{self.emp_commission}")

class PartTimeEmployee(Employee):
    def __init__(self, empID, empName, empSalary):
        super().__init__(empID, empName, empSalary)

class BCICleaner(PartTimeEmployee):
    def __init__(self, empID, empName, empSalary):
        super().__init__(empID, empName, empSalary)
        
class Cleaner(PartTimeEmployee):
    def __init__(self, empID, empName, empSalary):
        super().__init__(empID, empName, empSalary)

    def showEmp(self):
        super().showEmp()
        print(f"Employee ID: {self.empID}, Name: {self.empName}, Salary: Rs.{self.empSalary}")