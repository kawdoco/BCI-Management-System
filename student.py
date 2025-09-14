# student.py


from datetime import datetime
from course import Course
from reminder import Reminder
import json

class Student:
    """
    Represents a student in the BCI management system.
    """
    def __init__(self, studentID, studentName, studentNIC, studentEmail, studentContact, studentHometown, studentBio):
        self.studentID = studentID
        self.studentName = studentName
        self.studentNIC = studentNIC
        self.studentEmail = studentEmail
        self.studentContact = studentContact
        self.studentHometown = studentHometown
        self.studentBio = studentBio
        self.profilePicture = None
        self.enrolledCourses = {}  # Dictionary to store Course objects
        self.reminders = []  # List to store Reminder objects

    def createProfile(self, profilePicture=None):
        """Allows a student to create or update their profile."""
        if profilePicture:
            self.profilePicture = profilePicture
        print(f"Profile for {self.studentName} created successfully.")
        
    def viewProfile(self):
        """Displays the student's profile information."""
        print("--------------------")
        print(f"🎓 Student Profile: {self.studentName}")
        print("--------------------")
        print(f"Student ID: {self.studentID}")
        print(f"NIC Number: {self.studentNIC}")
        print(f"Email: {self.studentEmail}")
        print(f"Contact: {self.studentContact}")
        print(f"Hometown: {self.studentHometown}")
        print(f"Bio: {self.studentBio}")
        if self.profilePicture:
            print(f"Profile Picture: {self.profilePicture}")
        print("--------------------")

    def enrollCourse(self, course):
        """Enrolls the student in a new course."""
        if course.courseID not in self.enrolledCourses:
            self.enrolledCourses[course.courseID] = course
            print(f"{self.studentName} enrolled in {course.courseName}.")
        else:
            print(f"{self.studentName} is already enrolled in {course.courseName}.")

    def viewCourseModules(self):
        """Displays all enrolled course modules."""
        if not self.enrolledCourses:
            print("No courses enrolled yet.")
            return
        
        print("\n📚 My Courses:")
        for courseID, course in self.enrolledCourses.items():
            print(f"- {course.courseName} (ID: {courseID})")
            course.viewCourseDetails()
            print("---")

    def addReminder(self, reminderType, reminderDate, description):
        """Adds a new reminder for the student."""
        newReminder = Reminder(reminderType, reminderDate, description)
        self.reminders.append(newReminder)
        print(f"✅ New {reminderType} reminder added for {newReminder.reminderDate}.")

    def viewReminders(self):
        """Displays all upcoming reminders."""
        if not self.reminders:
            print("No reminders set.")
            return
        
        print("\n🔔 Upcoming Reminders:")
        for reminder in self.reminders:
            print(f"- Type: {reminder.reminderType}, Date: {reminder.reminderDate.strftime('%Y-%m-%d')}, Description: {reminder.description}")

    def getExamResults(self):
        """A placeholder for fetching and displaying exam results."""
        # This would typically load data from a database or a file like examResults.py
        # For simplicity, we'll demonstrate a sample result.
        from examResults import get_student_results
        results = get_student_results(self.studentID)
        
        if results:
            print(f"\n📊 Exam Results for {self.studentName}:")
            for module, data in results['modules'].items():
                print(f"  - Module: {module}")
                print(f"    Grade: {data['grade']:.2f} / 100")
                print(f"    GPA: {data['gpa']:.2f}")
            print(f"Overall GPA: {results['overall_gpa']:.2f}")
        else:
            print("No exam results found.")
            
    def display_performance_graph(self):
        """
        A placeholder for displaying a performance graph.
        This would use a library like matplotlib to generate a chart.
        """
        print("\n📈 Student Performance Graph (Example):")
        # In a real application, this would use a library like matplotlib
        # and data from the exam results to generate and display a graph.
        print("  ")

# --- Helper function for demonstration ---
def save_student_data(student):
    """Saves student data to a JSON file."""
    data = {
        'studentID': student.studentID,
        'studentName': student.studentName,
        'studentNIC': student.studentNIC,
        'studentEmail': student.studentEmail,
        'studentContact': student.studentContact,
        'studentHometown': student.studentHometown,
        'studentBio': student.studentBio,
        'profilePicture': student.profilePicture,
        # Convert Course objects to dictionaries
        'enrolledCourses': {
            courseID: {
                'courseID': course.courseID,
                'courseName': course.courseName,
                'lecturer': course.lecturer,
                'credits': course.credits,
                'venue': course.venue,
                'time': course.time,
                'exams': course.exams,
                'assignments': course.assignments,
                'feedbackForms': course.feedbackForms,
                'pastPapers': course.pastPapers,
                'modelPapers': course.modelPapers,
                'lectureNotes': course.lectureNotes
            } for courseID, course in student.enrolledCourses.items()
        },
        # Convert Reminder objects to dictionaries, handling datetime
        'reminders': [
            {
                'reminderType': r.reminderType,
                'reminderDate': r.reminderDate.strftime('%Y-%m-%d %H:%M:%S'), # Format datetime as a string
                'description': r.description
            } for r in student.reminders
        ]
    }
    with open(f'{student.studentID}_data.json', 'w') as f:
        json.dump(data, f, indent=4)
    print(f"Data for {student.studentName} saved to {student.studentID}_data.json.")
        
if __name__ == '__main__':
    # --- Demonstration of the system ---
    print("Welcome to the BCI Management System!")
    
    # 1. Create a student profile
    student1 = Student(
        studentID="bsit241013",
        studentName="K Sithumini Anupama Grero",
        studentNIC="981234567V",
        studentEmail="k.sithu@example.com",
        studentContact="0711234567",
        studentHometown="Negombo",
        studentBio="Enthusiastic IT student."
    )
    student1.createProfile("profile_pic_bsit241013.jpg")

    # 2. Define courses
    oop_course = Course(
        courseID="BSIT 12013",
        courseName="Object-Oriented Programming",
        lecturer="Dr. Akila",
        credits=4,
        venue="Lecture Hall A",
        time="9:00 AM - 12:00 PM"
    )
    sad_course = Course(
        courseID="BSIT 12043",
        courseName="System Analysis & Design",
        lecturer="Prof. Dias",
        credits=3,
        venue="Online",
        time="1:00 PM - 3:00 PM"
    )

    # 3. Add course components
    oop_course.addAssignment("Day 1 Assignment", "2025-07-20", "day1_assignment.zip")
    oop_course.addExam("Midterm Exam", "2025-10-15", "online")
    oop_course.addLectureNote("OOP-Lecture 1.pdf")
    oop_course.addPastPaper("OOP-Past_Papers.zip")
    
    # 4. Enroll student in courses
    student1.enrollCourse(oop_course)
    student1.enrollCourse(sad_course)

    # 5. View student details and courses
    student1.viewProfile()
    student1.viewCourseModules()

    # 6. Add and view reminders
    student1.addReminder("Assignment Deadline", datetime(2025, 9, 20), "Submit OOP assignment.")
    student1.addReminder("Exam Date", datetime(2025, 10, 15), "Midterm Exam for OOP.")
    student1.viewReminders()

    # 7. Get exam results and display performance
    student1.getExamResults()
    student1.display_performance_graph()
    
    # 8. Save student data for persistence
    save_student_data(student1)