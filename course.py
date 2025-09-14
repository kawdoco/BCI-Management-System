# course.py

from datetime import datetime

class Course:

    """
    Represents a single course module.
    """

    def __init__(self, courseID, courseName, lecturer, credits, venue, time):
        self.courseID = courseID
        self.courseName = courseName
        self.lecturer = lecturer
        self.credits = credits
        self.venue = venue
        self.time = time
        self.exams = {}         # Stores exam details
        self.assignments = {}   # Stores assignment details
        self.feedbackForms = [] # Stores feedback form links/details
        self.pastPapers = []    # Stores file names of past papers
        self.modelPapers = []   # Stores file names of model papers
        self.lectureNotes = []  # Stores file names of lecture notes

    def addExam(self, examName, examDate, venue="online"):

        """Adds an exam to the course."""

        self.exams[examName] = {"date": examDate, "venue": venue}
        
    def addAssignment(self, assignmentName, deadline, fileName):

        """Adds an assignment to the course."""

        self.assignments[assignmentName] = {"deadline": deadline, "fileName": fileName, "isSubmitted": False}

    def submitAssignment(self, assignmentName):

        """Marks an assignment as submitted."""

        if assignmentName in self.assignments:
            self.assignments[assignmentName]["isSubmitted"] = True
            print(f"Assignment '{assignmentName}' submitted successfully.")

    def addFeedbackForm(self, formLink):

        """Adds a feedback form link."""

        self.feedbackForms.append(formLink)
    
    def addPastPaper(self, fileName):

        """Adds a past paper for download."""

        self.pastPapers.append(fileName)

    def addModelPaper(self, fileName):

        """Adds a model paper for download."""

        self.modelPapers.append(fileName)

    def addLectureNote(self, fileName):

        """Adds a lecture note for download."""

        self.lectureNotes.append(fileName)

    def viewCourseDetails(self):

        """Displays all details for the course module."""

        print(f"\n-- {self.courseName} --")
        print(f"Lecturer: {self.lecturer}")
        print(f"Credits: {self.credits}")
        print(f"Venue: {self.venue}")
        print(f"Time: {self.time}")

        print("\n--- Exams ---")

        if not self.exams:
            print("No exams scheduled.")

        for examName, details in self.exams.items():
            print(f"- {examName}: Date: {details['date']}, Venue: {details['venue']}")

        print("\n--- Assignments ---")

        if not self.assignments:
            print("No assignments posted.")
            
        for name, details in self.assignments.items():
            status = "Submitted" if details["isSubmitted"] else "Pending"
            print(f"- {name}: Deadline: {details['deadline']}, Status: {status}")

        print("\n--- General Resources ---")
        print(f"Lecture Notes: {len(self.lectureNotes)} file(s)")
        print(f"Past Papers: {len(self.pastPapers)} file(s)")
        print(f"Model Papers: {len(self.modelPapers)} file(s)")