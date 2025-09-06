from abc import ABC, abstractmethod
class AverageCalculator(ABC):
    def studentAverage(bcistudents):
        total_gpa = 0.0
        count = 0

        for bcistudent in bcistudents:
             total_gpa += float(bcistudent.showAverage())
             count += 1

        if count > 0:
            average = total_gpa / count
            print("Average GPA of Students: {}".format(average))

    @abstractmethod
    def courseAverage(degree):
        print("\nCourse Average Summary...\n")
        for course in degree:
            avg = sum(course.subMarks.values()) / len(course.subMarks)
            print(f"- {course.courseName}: {round(avg, 1)}")


    def couAve(self):
        total = sum(self.subMarks.values())
        average = total / len(self.subMarks)
        print(f"Average Subject Marks: {average} \n")
        return average




#def setCourse():
#    return [
#        Course("BCI001", "Aquinas Diploma", "3 months", "Rs. 32000"),
#        Course("BCI002", "IT Diploma", "4 months", "Rs. 35000"),
#        Course("BCI003", "BSc. IT Degree", "4 yrs", "Rs. 950000"),
#        Course("BCI004", "BSc. SE Degree", "4 yrs", "Rs. 950000")
#    ]

#def create_students(courses):

#    students = []

#    for i in range(1, 6):
#        s = Student()
#        course = random.choice(courses).get_course_name()

#        final_result = random.randint(50, 100)
#        s.setStudent(f"S(i:03)", f"Student(i)", course, f"200(i)-01-01", final_result)
#        students.append(s)

#    return students

#def calculate_avg(students):
#    total = sum(s.get_final_result{} for s in students)
#    return total / len(students)

#if __name__ == "__main__":
#    courses = create_courses()
#    students = create_students(courses)

#    print("Allocated Students and Courses: \n")
#    for s in students:
#        s.showStudents()

#    avg_result = calculate_avg(students)
#    print(f"\nAverage Final Result of Students: {avg_result:.2f}")