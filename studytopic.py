class StudyTopic:
    def __init__(self, name, subject, difficulty=3):
        self.name = name
        self.subject = subject
        self.difficulty = difficulty
        self.reviews_completed = 0
    def record_review(self):
        self.reviews_completed += 1
    def needs_review(self):
        if self.reviews_completed == 0 or self.difficulty >= 4:
            return True
        return False
    def update_difficulty(self, new_difficulty):
        if 1 <= new_difficulty <= 5:
            self.difficulty = new_difficulty
        else:
            print("Difficulty must be between 1 and 5.")
    def summary(self):
        return (
            f"{self.name} ({self.subject}) - "
            f"Difficulty: {self.difficulty}, Reviews: {self.reviews_completed}")