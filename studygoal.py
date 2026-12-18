class StudyGoal:
    def __init__(self, title, target_minutes):
        self.title = title
        self.target_minutes = target_minutes
        self.completed_minutes = 0
    def add_progress(self, minutes):
        self.completed_minutes +=minutes
    def is_completed(self):
        return self.completed_minutes >= self.target_minutes
    def remaining_minutes(self):
        if self.completed_minutes >= self.target_minutes:
            return 0
        return self.target_minutes - self.completed_minutes
    def goal_summary(self):
        return f"{self.title} {self.completed_minutes}/{self.target_minutes}  min"