from studytopic import StudyTopic
from studysession import StudySession
from studyplanner import StudyPlanner
from studygoal import StudyGoal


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
