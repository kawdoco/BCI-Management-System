# reminder.py

from datetime import datetime

class Reminder:
    
    """Represents a notification or reminder for a student."""

    def __init__(self, reminderType, reminderDate, description):
        self.reminderType = reminderType
        self.reminderDate = reminderDate  # A datetime object
        self.description = description