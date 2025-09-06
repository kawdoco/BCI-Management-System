from  abc import ABC, abstractmethod

class Student(ABC):
    TotalStudents = 0
    def __init__(self, studentID, studentName, studentDOB, studentCourse, studentGPA, finalResults):
        self.studentID = studentID
        self.studentName = studentName
        self.studentDOB = studentDOB
        self.studentCourse = studentCourse
        self.StudentGPA = studentGPA
        self.finalResults = finalResults
        Student.TotalStudents += 1

    @abstractmethod
    def showAverage(self):
        return self.StudentGPA
    
    @abstractmethod
    def __str__(self):
        return f"{self.studentName}"

    @abstractmethod
    def updatefinalResults(self, newfinalResults):
        self.finalResults = newfinalResults

    @abstractmethod
    def showStudent(self):
        pass

class BCIStudent(Student):
    
    TotalStudents = 0
    def __init__(self, studentID, studentName, studentDOB, studentCourse, studentGPA, finalResults):
        self.studentID = studentID
        self.studentName = studentName
        self.studentDOB = studentDOB
        self.studentCourse = studentCourse
        self.StudentGPA = studentGPA
        self.finalResults = finalResults
        Student.TotalStudents += 1

    def showAverage(self):
        return self.StudentGPA
    
    def __str__(self):
        return f"{self.studentName}"

    def updatefinalResults(self, newfinalResults):
        self.finalResults = newfinalResults

    @abstractmethod
    def showStudent(self):
        print("studentID: {} \nstudentname: {} \nstudentDOB: {} \nstudentCourse: {} \nstudentGPA: {} \nfinalResults: {} \n".format(
        self.studentID, self.studentName, self.studentDOB, self.studentCourse, self.StudentGPA, self.finalResults))


class BCIUndergraduate(BCIStudent):

    def showStudent(self):
        print(f"Undergraduate ID: {self.studentID}, Name: {self.studentName}, DOB: {self.studentDOB}, Course: {self.studentCourse}, GPA: {self.StudentGPA}, Final Results: {self.finalResults}")

class BCIPostgraduate(BCIStudent):

    def showStudent(self):
        print(f"Postgraduate  ID: {self.studentID}, Name: {self.studentName}, DOB: {self.studentDOB}, Course: {self.studentCourse}, GPA: {self.StudentGPA}, Final Results: {self.finalResults}")

if __name__ == "__main__":
    bcistudent1 = BCIUndergraduate("A1", "Nethmi Himashi  ", "08/01/2005", "Software Engineering   ", 3.5, "Pass")
    bcistudent2 = BCIUndergraduate("A2", "Chamod Fernando ", "24/06/2004", "Information Technology ", 2.5, "Fail")
    bcistudent3 = BCIUndergraduate("A5", "Ishan Fernando  ", "10/10/2001", "Business Management    ", 2.0, "Fail\n")
    bcistudent4 = BCIPostgraduate("A3", "Dinethma Perera ", "15/03/2003", "Computer Science       ", 3.0, "Pass")
    bcistudent5 = BCIPostgraduate("A4", "Himashi Fernando", "20/05/2004", "Business Administration", 3.2, "Pass\n")
            
    bcistudents = [bcistudent1, bcistudent2, bcistudent3, bcistudent4, bcistudent5]

    print("\t\t\t\t\t\t === Student Details === \n")
    for bcistudent in bcistudents:
        bcistudent.showStudent()