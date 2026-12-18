class StudySession:
    def __init__(self, topic, minutes, notes=""):
        self.topic = topic
        self.minutes = minutes
        self.notes = notes
    def complete_session(self):
        self.topic.record_review()
    def add_notes(self, extra_notes):   
        if self.notes:
            self.notes = f"{self.notes} | {extra_notes}"
        else:
            self.notes = extra_notes
    def is_long_session(self):
        return self.minutes >= 30
    def session_summary(self):
        return f"{self.topic.name} - {self.minutes} | Notes: {self.notes}"