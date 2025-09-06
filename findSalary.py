from abc import ABC, abstractmethod
class Salary(ABC):
    def __init__(self, empName):
        self.empName = empName

    @abstractmethod
    def showSalary(self):
        pass

class BCISalaryEmpSalary(Salary):
    def __init__(self, empName, hourly_rate, hours_worked):
        super().__init__(empName)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = hours_worked

    def cal_salary(self):
        return self.hourly_rate * self.hours_worked

    def showSalary(self):
        print(f"Employee name: {self.empName}, Hours Rate: {self.hourly_rate}, Hours worked: {self.hours_worked}, Employee Salary: {self.cal_salary()} ")

class BCICommisionBasedEmpSalary(Salary):
    def __init__(self, empName, salary, commission):
        super().__init__(empName)
        self.salary = float(salary)
        self.commission = float(commission)

    def cal_TotalSalary(self):
        return self.salary + self.commission

    def showSalary(self):
        print(f"Employee Name: {self.empName}, Employee Salary: {self.salary}, Employeee commission: {self.commission}, Employee's Total Salary: {self.cal_TotalSalary()}")

class BCIPartTimeEmpSalary(Salary):
    def __init__(self, empName, salary, commission):
        super().__init__(empName)
        self.salary = float(salary)

    def cal_TotalSalary(self):
        return self.salary + self.commission

    def showSalary(self):
        print(f"Employee Name: {self.empName}, Employee Salary: {self.salary}, Employeee commission: {self.commission}, Employee's Total Salary: {self.cal_TotalSalary()}")