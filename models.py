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
    
class StudyPlanner:
    def __init__(self, student_name):
        self.student_name = student_name
        self.topics = []
        self.sessions = []
        self.goals = []
    def add_topic(self, topic):
        self.topics.append(topic)
    def add_session(self, session):
        self.sessions.append(session)
    def add_goal(self, goal):
        self.goals.append(goal)
    def planner_summary(self):
        return f"{self.student_name}: {len(self.topics)} topics, {len(self.sessions)} sessions, {len(self.goals)} goals"

topic = StudyTopic("python Lists", "programming")
print(topic.reviews_completed)
topic.record_review()
print(topic.reviews_completed)
print(topic.needs_review())
topic.update_difficulty(5)
print(topic.summary())
stats = StudyTopic("statistics", "math")
forces = StudyTopic("Forces and vectors", "statics")
forces.record_review()
forces.update_difficulty(2)
planner = StudyPlanner("Breno")
planner.add_topic(stats)
planner.add_topic(forces)

session = StudySession(forces, 45, "practiced forces and vectors")
session.complete_session()
session.add_notes("Revied vector addition")
planner.add_session(session)

goal = StudyGoal("study goal", 120)
goal.add_progress(session.minutes)
planner.add_goal(goal)

print(stats.summary())
print(forces.summary())
print(session.session_summary())
print(goal.goal_summary())
print(planner.planner_summary())
