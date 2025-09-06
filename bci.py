from re import match
from findavg import AverageCalculator
from student import BCIUndergraduate, BCIPostgraduate
from course import BCIDegree, BCIDiploma, BCICertificate
from employee import Lectures, Administrators, Marketing, Cleaner
from findSalary import BCISalaryEmpSalary, BCICommisionBasedEmpSalary, BCIPartTimeEmpSalary
from faculty import BCIFaculties
from campus import BCICampus
from userpass import username, password


def main():
    username
    password
    while True:
        name = input("Enter USERNAME: ")
        pwd = input("Enter PASSWORD: ")

        if name == username and pwd == password:
            print("\n ...Welcome to the BCI Campus Management System...\n")
            print("1. Student Management System")
            print("2. Course Management System")
            print("3. Employee Management System")
            print("4. Faculties")
            print("5. Campus Information")
            print("6. Employee Salaries")
            print("7. Exit")
            print("---------------------------------------------------------------------------")
            choice = input("Enter your choice: ")

            if choice == '1':
                bcistudent1 = BCIUndergraduate("A1", "Nethmi Himashi  ", "08/01/2005", "Software Engineering   ", 3.5, "Pass")
                bcistudent2 = BCIUndergraduate("A2", "Chamod Fernando ", "24/06/2004", "Information Technology ", 2.5, "Fail")
                bcistudent3 = BCIUndergraduate("A5", "Ishan Fernando  ", "10/10/2001", "Business Management    ", 2.0, "Fail\n")
                bcistudent4 = BCIPostgraduate ("A3", "Dinethma Perera ", "15/03/2003", "Computer Science       ", 3.0, "Pass")
                bcistudent5 = BCIPostgraduate ("A4", "Himashi Fernando", "20/05/2004", "Business Administration", 3.2, "Pass\n")
            
                bcistudents = [bcistudent1, bcistudent2, bcistudent3, bcistudent4, bcistudent5]

                for bcistudent in bcistudents:
                    bcistudent.showStudent()
                AverageCalculator.studentAverage(bcistudents)


            elif choice == '2':
                print("\nStudent Details...")
                print("1. BCI Degree student details")
                print("2. BCI Diploma student details")
                print("3. BCI certificate Courses student details")
                choice = input("Enter your choice: ")

                if choice == '1':

                    bcistudent1 = BCIUndergraduate("A1", "Nethmi Himashi", "08/01/2005", "Software Engineering", 3.5, "Pass")
                    bcistudent2 = BCIUndergraduate("A2", "Chamod Fernando", "24/06/2004", "Information Technology", 2.5, "Fail")
                    bcistudent3 = BCIUndergraduate("A5", "Ishan Fernando  ", "10/10/2001", "Business Management    ", 2.0, "Fail")
                    bcistudent4 = BCIPostgraduate("A3", "Dinethma Perera", "15/03/2003", "Computer Science", 3.0, "Pass")
                    bcistudent5 = BCIPostgraduate("A4", "Himashi Fernando", "20/05/2004", "Business Administration", 3.2, "Pass")

                    print("\n=== BCI Degree Programes ===\n")

                    subject1 = ["AI", "DMS", "Python", "Computer Architecture", "MIT"]
                    marks1 = {
                        "AI": 54,
                        "DMS": 85,
                        "Python": 76,
                        "Computer Architecture": 48,
                        "MIT": 92
                    }
                    degree1 = BCIDegree("D101", "Software Engineering", "4 years", 950000, 3, subject1, bcistudent1)
                    degree1.addSubMarks(marks1)

                    subject2 = ["AI", "Python", "DataBase", "IT", "HTML"]
                    marks2 = {
                        "AI": 45,
                        "Python": 61,
                        "DataBase": 90,
                        "IT": 54,
                        "HTML": 89
                    }
                    degree2 = BCIDegree("D102", "Information Technology", "4 years", 950000, 3, subject2, bcistudent2)
                    degree2.addSubMarks(marks2)

                    subject3 = ["Business Management", "Marketing", "Finance", "Accounting", "Economics"]
                    marks3 = {
                        "Business Management": 85,
                        "Marketing": 90,
                        "Finance": 78,
                        "Accounting": 88,
                        "Economics": 92
                    }
                    degree3 = BCIDegree("D103", "Business Management", "4 years", 900000, 3, subject3, bcistudent3)
                    degree3.addSubMarks(marks3)

                    subject4 = ["AI", "Java", "Big Data Analysis", "Machine Learning", "Data Science"]
                    marks4 = {
                        "AI": 76,
                        "Java": 63,
                        "Big Data Analysis": 49,
                        "Machine Learning": 54,
                        "Data Science": 68
                    }
                    degree4 = BCIDegree("D104", "Computer Science", "4 years", 1500000, 4, subject4, bcistudent4)
                    degree4.addSubMarks(marks4)

                    subject5 = ["Bussiness Admministration", "Financial Management", "Marketing", "Accounting", "Economics"]
                    marks5 = {
                        "Bussiness Admministration": 65,
                        "Financial Management": 93,
                        "Marketing": 59,
                        "Accounting": 46,
                        "Economics": 95
                    }
                    degree5 = BCIDegree("D105", "Business Administration", "4 years", 900000, 3, subject5, bcistudent5)
                    degree5.addSubMarks(marks5)

                    degrees = [degree1, degree2, degree3, degree4, degree5]
                    for deg in degrees:
                        deg.showCourse()

                    AverageCalculator.courseAverage(degrees)

                elif choice =='2':

                    bcistudent2 = BCIUndergraduate("A2", "Chamod Fernando", "24/06/2004", "Information Technology", 2.5, "Fail")

                    print("\n=== BCI Diploma Course ===\n")

                    subject6 = ["Photoshop", "Light Room", "Illustrate", "CorelDraw", "3D Animation"]
                    marks6 = {
                        "Photoshop": 78,
                        "Light Room": 93,
                        "Illustrate": 67,
                        "CorelDraw": 85,
                        "3D Animation": 90
                    }
                    diploma1 = BCIDiploma("D201", "Diploma in English", "2 years", 50000, 2, subject6, bcistudent2)
                    diploma1.addSubMarks(marks6)
                    diploma1.showCourse()

                    AverageCalculator.couAve(diploma1)

                elif choice == '3':

                    print("\n=== BCI Certificate Course ===\n")

                    subject7 = ["Logic Gates", "Data Types", "Number Systems"]
                    marks7 = {
                        "Logic Gates" : 96,
                        "Data Types": 82,
                        "Number Systems": 56
                    }
                    certificate1 = BCICertificate("C301", "Certificate in Information Technology", "6 months", 35000, 1, subject7)
                    certificate1.addSubMarks(marks7)
                    certificate1.showCourse()
                    
                    AverageCalculator.couAve(certificate1)

                else:
                    print("Invalid number. Try again...")


            elif choice == '3':
                print("\n=== BCI Salary Employee ===\n")
                jd = Lectures("R101", "John Doe    ", 150000, "Mathematics for IT/SE")
                jd.showEmp()

                sp = Lectures("R102", "Samith Perea", 260000, "Computer Science")
                sp.showEmp()

                nj = Administrators("R103", "N.J.Dias    ", 130000)
                nj.showEmp()

                print("\n=== BCI Commission Based Employee ===\n")
                js = Marketing("N201", "Jane Smith     ", 89000, 5000)
                js.showEmp()

                jm = Marketing("N202", "Jayantha Mendis", 56000, 6400)
                jm.showEmp()

                print("\n=== BCI Part Time Employee ===\n")
                fj = Cleaner("P301", "Frank Jay ", 45000)
                fj.showEmp()

                ns = Cleaner("P302", "Nick Smith", 40000)
                ns.showEmp()


            elif choice == '4':
                print("\n=== BCI Faculties ====\n")
                fac1 = BCIFaculties("School of Computing")
                fac1.showFaculties()

                fac2 = BCIFaculties("School of Business")
                fac2.showFaculties()

                fac3 = BCIFaculties("School of Education")
                fac3.showFaculties()

                fac4 = BCIFaculties("School of Psychology & Counelling")
                fac4.showFaculties()

                fac5 = BCIFaculties("Academy of English")
                fac5.showFaculties()

                fac6 = BCIFaculties("Academy of Music")
                fac6.showFaculties()


            elif choice == '5':
                print("\n                                                                   BCI\n")
                print("                                                             Aspire to Inspire")
                campus = BCICampus("To be a prestigious seat of learning in the region that brings out the best version of the learner who will make a difference in the community.", "To nurture human capabilities and values in a collaborative environment through a holistic education process.", "Benedict XVI Catholic International Institute of Higher Education, 495, Minuwangoda Road, Bolawalana, Negombo, Sri Lanka.",
                                "+94 31 2224 422, +94 31 2224 333, +94 70 6035 100, +94 76 6989 797", "+94 31 2231 950", "info@bci.lk")
                campus.show_campus_info()


            elif choice == '6':
                print("\n=== BCI Employee Salaries ===\n")
                jdd = BCISalaryEmpSalary("John Doe     ", 20000, 4)
                jdd.showSalary()

                spp = BCISalaryEmpSalary("Samith Perera", 25000, 3)
                spp.showSalary()

                print("\n=== BCI Non-Academic Employee ===\n")
                njj = BCICommisionBasedEmpSalary("N.J.Dias     ", 30000, 3)
                njj.showSalary()
             
                jss = BCICommisionBasedEmpSalary("Jane Smith     ", 50000, 5000)
                jss.showSalary()

                print("\n=== BCI Non-Academic Employee ===\n")
                jmm = BCIPartTimeEmpSalary("Jayantha Mendis", 50000, 6000)
                jmm.showSalary()

                fjj = BCIPartTimeEmpSalary("Frank Jay      ", 60000, 7500)
                fjj.showSalary()


            elif choice == '7':
                print("Exiting the BCI Campus Management System. Goodbye!")
                break   
            else:
                print("Invalid choice. Please try again.")
        else:
            print("Invalid username and password, please try again...")

if __name__ == "__main__":
    main()