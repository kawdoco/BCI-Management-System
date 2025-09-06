from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, empID, empName):
        self.empID = empID
        self.empName = empName

    @abstractmethod
    def showEmp(self):
        pass

class BCIEmployee(Employee):
    def __init__(self, empID, empName):
        self.empID = empID
        self.empName = empName
        ##self.empSalary = empSalary

    ##def getSalary(self):
    ##    return self.empSalary

    @abstractmethod
    def showEmp(self):
        pass

class BCIAcademicEmployee(BCIEmployee):
    def __init__(self, empID, empName, subject):
        super().__init__(empID, empName)
        self.subject = subject

    def showEmp(self):
        super().showEmp()
        print(f"Academic Employee => ID: {self.empID}, Name: {self.empName}, Subject: {self.subject}")


class BCINonAcademicEmployee(BCIEmployee):
    def __init__(self, empID, empName):
        super().__init__(empID, empName)
        ##self.commission = commission

    ##def cal_TotalSalary(self):
    ##    return self.getSalary() + self.commission

    def showEmp(self):
        super().showEmp()
        print(f"NonAcademic Employee => ID: {self.empID}, Name: {self.empName}")


if __name__ == "__main__":
    jd = BCIAcademicEmployee("R101", "John Doe    ", "Mathematics")
    sp = BCIAcademicEmployee("R102", "Samith Perea", "Software Engineering Methods")
    nj = BCIAcademicEmployee("R103", "N.J.Dias    ", "Computer Architecture")
    acemps = [jd, sp, nj]

    print("\n\t\t\t=== BCI Academic Employee ===\n")
    for acemp in acemps:
        acemp.showEmp()

    js = BCINonAcademicEmployee("N201", "Jane Smith")
    jm = BCINonAcademicEmployee("N202", "Jayantha Mendis")
    fj = BCINonAcademicEmployee("N203", "Frank Jay")
    nonacemps = [js, jm, fj]

    print("\n\t\t\t=== BCI Non-Academic Employee ===\n")
    for nonacemp in nonacemps:
        nonacemp.showEmp()