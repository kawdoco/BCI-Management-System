from abc import ABC, abstractmethod

class Campus(ABC):
    def __init__(self, vision, mission, address, phone_no, fax, email):
        self.vision = vision
        self.mission = mission
        self.address = address
        self.phone_no = phone_no
        self.fax = fax
        self.email = email

    @abstractmethod
    def show_campus_info(self):
        pass

class BCICampus(Campus):
    def __init__(self, vision, mission, address, phone_no, fax, email):
        super().__init__( vision, mission, address, phone_no, fax, email)

    def show_campus_info(self):
        print(f"\nOur VISION: {self.vision} \n\nOur MISSION: {self.mission} \n\nAddress: {self.address} \n\nPhone numbers: {self.phone_no} \nFax: {self.fax} \nE-mail: {self.email}")
        