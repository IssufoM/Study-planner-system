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