from abc import ABC, abstractmethod 
class Faculty(ABC):
    def __init__(self, facultyName):
        self.facultyName = facultyName

    @abstractmethod
    def showFaculties(self):
        pass

class BCIFaculties(Faculty):
    def __init__(self, facultyName):
        super().__init__(facultyName)

    def showFaculties(self):
        print(f"Faculty Name: {self.facultyName}")