from abc import ABC, abstractmethod

class Course(ABC):

    def __init__(self, course_ID, courseName, courseDuration, courseFees, courseCredit, subject):
        self.course_ID = course_ID
        self.courseName = courseName
        self.courseDuration = courseDuration
        self.courseFees = courseFees
        self.courseCredit = courseCredit
        self.subject = subject
        self.subMarks = {}

    def get_coursename(self):
        return self.courseName

    @abstractmethod
    def showCourse(self):
        print(f"Course ID: {self.course_ID} \nCourse Name: {self.courseName} \nCourse Duration: {self.courseDuration} \nCourse Fees: {self.courseFees} \nCourse Fees: {self.courseFees} \nCourse Credit: {self.courseCredit} \nSubject: {self.subject}")

    """def updateCourse(self, newCourseName):
        self.__courseName = newCourseName"""

class BCIDegree(Course):
    
    def __init__(self, course_ID, courseName, courseDuration, courseFees, courseCredit, subject, studentName):
        super().__init__(course_ID, courseName, courseDuration, courseFees, courseCredit, subject)
        self.studentName = studentName

    def addSubMarks(self, marks):
        self.subMarks = marks

    def showCourse(self):
        super().showCourse()
        print(f"Student Name: {self.studentName}")
        avg = sum(self.subMarks.values()) / len(self.subMarks)
        print(f"Average Marks: {round(avg, 1)}\n")

    
class BCIDiploma(Course):

    def __init__(self, course_ID, courseName, courseDuration, courseFees, courseCredit, subject, studentName):
        super().__init__(course_ID, courseName, courseDuration, courseFees, courseCredit, subject)
        self.studentName = studentName

    def addSubMarks(self, marks):
        self.subMarks = marks

    def showCourse(self):
        super().showCourse()
        print(f"Student Name: {self.studentName}")
        
    

class BCICertificate(Course):
    def __init__(self, course_ID, courseName, courseDuration, courseFees, courseCredit, subject):
        super().__init__(course_ID, courseName, courseDuration, courseFees, courseCredit, subject)

    def addSubMarks(self, marks):
        self.subMarks = marks

    def showCourse(self):
        super().showCourse()
