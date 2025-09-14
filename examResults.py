# examResults.py

def get_student_results(studentID):
    """
    Simulates fetching exam results for a given student ID.
    In a real system, this would query a database.
    """
    
    sample_data = {
        "bsit241013": {
            "overall_gpa": 3.75,
            "modules": {
                "Object-Oriented Programming": {"grade": 85.00, "gpa": 4.0},
                "System Analysis & Design": {"grade": 90.00, "gpa": 4.0},
                "Introduction to Probability & Statistics": {"grade": 65.00, "gpa": 3.0}
            }
        },
        "other_id": {
            # ... other student data
        }
    }
    return sample_data.get(studentID, None)