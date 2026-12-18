# Study Planner System

A Python application that helps a student organise their study by tracking **study topics**, **study sessions** and **study goals**. The project is built with Object-Oriented Programming (OOP), and each class lives in its own file.

**Author:** Breno Salimone De Mario Maculuve (GH1060179)

---

## 1. Features

- Create study topics with a subject and a difficulty level (1–5).
- Track how many times each topic has been reviewed.
- Check which topics still need review (never reviewed, or difficulty 4 or higher).
- Record study sessions with their length in minutes and notes.
- Automatically count a completed session as a review of its topic.
- Set study goals in minutes and track progress and remaining time.
- Keep all topics, sessions and goals for one student in a planner.

---

## 2. Project structure

```
├── main.py            # Runs the program (creates objects and prints results)
├── studytopic.py      # StudyTopic class
├── studysession.py    # StudySession class
├── studygoal.py       # StudyGoal class
├── studyplanner.py    # StudyPlanner class
├── models.py          # All four classes in one file (single-file version)
└── README.md
```

---

## 3. Requirements

- Python 3.8 or higher
- No external libraries are needed

---

## 4. How to run

1. Download or clone the project.
2. Open the project folder in Visual Studio Code (or any editor).
3. Open a terminal in the project folder.
4. Run:

```
python main.py
```

Expected output:

```
0
1
False
python Lists (programming) - Difficulty: 5, Reviews: 1
statistics (math) - Difficulty: 3, Reviews: 0
Forces and vectors (statics) - Difficulty: 2, Reviews: 2
Forces and vectors - 45 | Notes: practiced forces and vectors | Revied vector addition
study goal 45/120  min
Breno: 2 topics, 1 sessions, 1 goals
```

---

## 5. How to use

All operations are written in `main.py`. Edit that file to add your own topics, sessions and goals.

### 5.1 Study topics

```python
from studytopic import StudyTopic

topic = StudyTopic("Python Lists", "Programming")      # difficulty defaults to 3
hard_topic = StudyTopic("Statistics", "Math", 4)       # set difficulty yourself

topic.record_review()           # adds 1 to the review count
topic.needs_review()            # True if never reviewed or difficulty >= 4
topic.update_difficulty(5)      # only accepts values from 1 to 5
print(topic.summary())          # Python Lists (Programming) - Difficulty: 5, Reviews: 1
```

### 5.2 Study sessions

```python
from studysession import StudySession

session = StudySession(topic, 45, "Practised list methods")

session.complete_session()              # also records a review on the topic
session.add_notes("Revised slicing")    # adds to the existing notes
session.is_long_session()               # True if 30 minutes or more
print(session.session_summary())
```

### 5.3 Study goals

```python
from studygoal import StudyGoal

goal = StudyGoal("Weekly study goal", 120)   # target in minutes

goal.add_progress(session.minutes)  # add minutes studied
goal.is_completed()                 # True when the target is reached
goal.remaining_minutes()            # minutes still needed (never below 0)
print(goal.goal_summary())          # Weekly study goal 45/120  min
```

### 5.4 Study planner

```python
from studyplanner import StudyPlanner

planner = StudyPlanner("Breno")
planner.add_topic(topic)
planner.add_session(session)
planner.add_goal(goal)
print(planner.planner_summary())    # Breno: 1 topics, 1 sessions, 1 goals
```

---

## 6. Classes overview

| Class | Main attributes | Methods |
|---|---|---|
| `StudyTopic` | name, subject, difficulty, reviews_completed | `record_review()`, `needs_review()`, `update_difficulty()`, `summary()` |
| `StudySession` | topic, minutes, notes | `complete_session()`, `add_notes()`, `is_long_session()`, `session_summary()` |
| `StudyGoal` | title, target_minutes, completed_minutes | `add_progress()`, `is_completed()`, `remaining_minutes()`, `goal_summary()` |
| `StudyPlanner` | student_name, topics, sessions, goals | `add_topic()`, `add_session()`, `add_goal()`, `planner_summary()` |

---

## 7. Known limitations

- Data is not saved; everything is lost when the program closes.
- There is no menu; you change `main.py` to use the system.
- Difficulty is only validated in `update_difficulty()`, not when a topic is created.
- Negative minutes are accepted for sessions and goal progress.
- Goal progress must be added by hand; it is not linked to sessions automatically.

---

## 8. Future improvements

- Save and load data with a CSV or JSON file.
- Add an interactive menu using `input()`.
- Validate all input (difficulty and minutes).
- Link sessions to goals so progress updates automatically.
- Add search and remove functions to the planner.
- Add automated tests with `unittest`.
