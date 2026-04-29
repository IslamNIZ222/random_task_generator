# Random Task Generator - Never Be Bored Again!

**Author:** [Кишева Арианна]

## Description

Random Task Generator is a powerful console-based application designed to help you overcome decision fatigue and productivity blocks. Instead of wasting time deciding what to do, let the app generate a random task for you! Whether you need inspiration for work, study, exercise, household chores, or health-related activities, this app has you covered.

The application uses the **Factory Pattern** to create different types of tasks and maintains a **history queue** of all generated tasks. All data is persisted locally in JSON format, so you never lose your task history.

## Features

### Core Features
- **Random task generation** - Get a completely random task with one click
- **Type-based generation** - Generate tasks for specific categories (Work, Sport, Study, Home, Health)
- **Difficulty-based generation** - Choose between Easy, Medium, or Hard tasks
- **Custom tasks** - Add your own tasks to the pool
- **Task completion tracking** - Mark tasks as completed and track progress
- **History queue** - View the last 100 generated tasks (FIFO queue)
- **Filtering** - Filter tasks by type or difficulty
- **JSON persistence** - All data saved automatically

### Task Types

| Type | Description | Examples |
|------|-------------|----------|
| **WORK** | Professional/office tasks | Complete project report, Attend team meeting, Review code |
| **SPORT** | Physical activities | 30-minute run, Yoga session, Strength training |
| **STUDY** | Educational activities | Read 20 pages, Complete online course, Practice coding |
| **HOME** | Household chores | Clean kitchen, Do laundry, Organize closet |
| **HEALTH** | Wellness activities | Meditate, Drink water, Get enough sleep |

### Difficulty Levels

| Level | Description | Typical Time |
|-------|-------------|--------------|
| **EASY** | Simple, quick tasks | 5-15 minutes |
| **MEDIUM** | Moderate effort tasks | 15-45 minutes |
| **HARD** | Challenging, time-consuming tasks | 45+ minutes |

## Architecture

### Design Patterns Used

| Pattern | Implementation |
|---------|----------------|
| **Factory Pattern** | TaskFactory creates different task types dynamically |
| **MVC Pattern** | Separation of Model, View, and Controller |
| **Queue Pattern** | History storage using deque (FIFO) |

### OOP Principles

| Principle | Implementation |
|-----------|----------------|
| **Encapsulation** | Private attributes with getters/setters in Task class |
| **Inheritance** | WorkTask, SportTask, StudyTask inherit from Task |
| **Polymorphism** | Different get_info() implementations for each task type |
| **Abstraction** | Base Task class with abstract methods |

### Architecture Diagram
┌─────────────────────────────────────────────────────────────┐
│ MAIN.py │
└─────────────────────────────────────────────────────────────┘
│
┌───────────────────┼───────────────────┐
▼ ▼ ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│ MODELS │ │ VIEW │ │ CONTROLLER │
├───────────────┤ ├───────────────┤ ├───────────────┤
│ - Task │ │ - Menu display│ │ - Command │
│ - WorkTask │ │ - User input │ │ processing │
│ - SportTask │ │ - Output │ │ - History mgmt│
│ - StudyTask │ │ - Statistics │ │ - Save/Load │
│ - HomeTask │ └───────────────┘ └───────────────┘
│ - HealthTask │
└───────────────┘
│ │ │
▼ ▼ ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│ FACTORY │ │ STORAGE │ │ UTILS │
├───────────────┤ ├───────────────┤ ├───────────────┤
│ - TaskFactory │ │ - JSON save │ │ - Validators │
│ - Templates │ │ - JSON load │ │ - Helpers │
└───────────────┘ └───────────────┘ └───────────────┘

text

## Installation & Run

### Prerequisites
- Python 3.8 or higher
- Git (optional, for cloning)

### Steps

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/random_task_generator.git
cd random_task_generator
Run the application

bash
python main.py
Run tests

bash
python tests/test_task_generator.py
Project Structure
text
random_task_generator/
├── main.py                 # Application entry point
├── models/
│   ├── __init__.py
│   └── task.py            # Task classes (Work, Sport, Study, Home, Health)
├── factories/
│   ├── __init__.py
│   └── task_factory.py    # Factory pattern implementation
├── controllers/
│   ├── __init__.py
│   └── controller.py      # Business logic and command processing
├── views/
│   ├── __init__.py
│   └── view.py            # User interface and display
├── storage/
│   ├── __init__.py
│   └── json_storage.py    # JSON file operations
├── utils/
│   ├── __init__.py
│   └── validators.py      # Input validation
├── tests/
│   ├── __init__.py
│   └── test_task_generator.py  # Test suite
├── data/
│   └── tasks.json         # Persistent storage (created automatically)
├── .gitignore
└── README.md
Usage Examples
Example 1: Generate Random Task
text
============================================================
RANDOM TASK GENERATOR - Never Be Bored Again!
============================================================

MAIN MENU:
------------------------------------------------------------
1. Generate random task
2. Generate task by type
3. Generate task by difficulty
4. View all tasks
5. View task history (queue)
6. Filter tasks by type
7. Filter tasks by difficulty
8. Add custom task
9. Mark task as completed
10. Save and exit
------------------------------------------------------------

Choose option (1-10): 1

🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉
YOUR RANDOM TASK IS:
🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉

[PENDING] [STUDY] Practice coding problems (Difficulty: MEDIUM)

Difficulty: MEDIUM

Good luck and have fun!
==================================================
Example 2: Generate Task by Type
text
Choose option (1-10): 2

Available types: WORK, SPORT, STUDY, HOME, HEALTH
Enter task type: SPORT

🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉
YOUR RANDOM TASK IS:
🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉

[PENDING] [SPORT] Go for a 30-minute run (Difficulty: MEDIUM)

Difficulty: MEDIUM
Example 3: Generate Task by Difficulty
text
Choose option (1-10): 3

Available difficulties: EASY, MEDIUM, HARD
Enter difficulty: HARD

🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉
YOUR RANDOM TASK IS:
🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉

[PENDING] [WORK] Complete project report (Difficulty: HARD)

Difficulty: HARD
Example 4: View All Tasks
text
Choose option (1-10): 4

All Tasks (5 tasks):
------------------------------------------------------------
1. [DONE] [WORK] Complete project report (Difficulty: HARD)
2. [PENDING] [SPORT] Go for a 30-minute run (Difficulty: MEDIUM)
3. [PENDING] [STUDY] Practice coding problems (Difficulty: MEDIUM)
4. [DONE] [HOME] Clean the kitchen (Difficulty: EASY)
5. [PENDING] [HEALTH] Meditate for 10 minutes (Difficulty: EASY)
------------------------------------------------------------

[SUCCESS] Completed: 2/5 tasks
Example 5: View Task History (Queue)
text
Choose option (1-10): 5

Task History (Last 8 of 25 tasks):
------------------------------------------------------------
1. [PENDING] [HEALTH] Drink 8 glasses of water (Difficulty: EASY)
2. [PENDING] [WORK] Send weekly status email (Difficulty: EASY)
3. [DONE] [STUDY] Read 20 pages of book (Difficulty: MEDIUM)
4. [PENDING] [SPORT] Do 50 pushups (Difficulty: HARD)
5. [DONE] [HOME] Vacuum rooms (Difficulty: EASY)
6. [PENDING] [WORK] Review code changes (Difficulty: MEDIUM)
7. [PENDING] [HEALTH] Take vitamins (Difficulty: EASY)
8. [PENDING] [STUDY] Learn new technology (Difficulty: HARD)
------------------------------------------------------------
Example 6: Filter Tasks by Type
text
Choose option (1-10): 6

Available types: WORK, SPORT, STUDY, HOME, HEALTH
Enter task type to filter: WORK

Tasks of type 'WORK' (3 tasks):
------------------------------------------------------------
1. [DONE] [WORK] Complete project report (Difficulty: HARD)
2. [PENDING] [WORK] Send weekly status email (Difficulty: EASY)
3. [PENDING] [WORK] Review code changes (Difficulty: MEDIUM)
------------------------------------------------------------
Example 7: Add Custom Task
text
Choose option (1-10): 8

--- ADD CUSTOM TASK ---
Task description: Build a personal website

Available types: WORK, SPORT, STUDY, HOME, HEALTH
Task type: WORK

Available difficulties: EASY, MEDIUM, HARD
Difficulty (EASY/MEDIUM/HARD): HARD

[SUCCESS] Custom task added successfully!

Task ID: 12345
Type: WORK
Description: Build a personal website
Difficulty: HARD
Created: 2024-01-15T10:30:00
Status: Pending
Example 8: Mark Task as Completed
text
Choose option (1-10): 9

All Tasks (5 tasks):
------------------------------------------------------------
1. [PENDING] [WORK] Complete project report (Difficulty: HARD)
2. [PENDING] [SPORT] Go for a 30-minute run (Difficulty: MEDIUM)
3. [PENDING] [STUDY] Practice coding problems (Difficulty: MEDIUM)
4. [PENDING] [HOME] Clean the kitchen (Difficulty: EASY)
5. [PENDING] [HEALTH] Meditate for 10 minutes (Difficulty: EASY)
------------------------------------------------------------

Enter task number: 1

[SUCCESS] Task marked as completed: Complete project report
Testing
Test Coverage
Test Category	Tests	Status
Task Creation	Create and manipulate tasks	✅ Passing
Factory Pattern	Generate tasks by type/difficulty	✅ Passing
Validators	Input validation tests	✅ Passing
Task Types	Polymorphism testing	✅ Passing
History Queue	FIFO behavior testing	✅ Passing
Edge Cases	Boundary conditions	✅ Passing
Serialization	JSON save/load	✅ Passing
Running Tests
bash
$ python tests/test_task_generator.py

============================================================
RUNNING RANDOM TASK GENERATOR TESTS
============================================================

Test 1: Task Creation
OK: Task creation passed!

Test 2: Task Factory
OK: Factory tests passed!

Test 3: Validator Tests
OK: Validator tests passed!

Test 4: Task Types
OK: Task types tests passed!

Test 5: History Queue
OK: History queue tests passed!

Test 6: Edge Cases
OK: Edge cases tests passed!

Test 7: Serialization
OK: Serialization tests passed!

============================================================
RESULTS: 7/7 tests passed
============================================================
Statistics & Analytics
When you exit the application, you'll see your productivity statistics:

text
==================================================
STATISTICS:
Total tasks: 25
Completed tasks: 18
Completion rate: 72.0%
History size: 25
==================================================
Queue Implementation Details
The history uses a FIFO (First-In-First-Out) queue implemented with collections.deque:

Maximum size: 100 tasks

Oldest tasks are automatically removed when limit is reached

Newest tasks are added to the end

View history shows most recent tasks first

text
Queue visualization:
[Oldest] Task1 → Task2 → Task3 → ... → Task100 [Newest]
                ↓
        Removed when Task101 arrives
Troubleshooting
Issue: JSON file not saving
Solution: Ensure the data directory exists. The application creates it automatically on first save.

Issue: Import errors in VS Code
Solution: Create all __init__.py files or configure Python path:

bash
# Create all init files
for dir in models factories controllers views storage utils tests; do
    echo "# $dir package" > $dir/__init__.py
done
Issue: Duplicate tasks in history
Note: The same task can appear multiple times if generated repeatedly. This is by design.

Issue: Very long task descriptions
Solution: Descriptions are limited to 200 characters. Use shorter descriptions.

Future Improvements
Add task categories (Work, Personal, Urgent)

Implement priority levels

Add due dates and reminders

Export statistics to CSV

GUI version with tkinter

Daily/weekly task planning

Achievement badges and gamification

Cloud sync across devices

Mobile app version

Integration with calendar apps

Voice command support

Contributing
This project is created for educational purposes. Feel free to:

Fork the repository

Add new task types

Improve the UI

Add more algorithms

Submit pull requests

License
This project is created for educational purposes as part of a course assignment.

Author
Кишева Арианна

GitHub: [Your GitHub Username]

Course: Final Project

Date: 2026

Version History
1.0.0 (Current)

Initial release

5 task types (Work, Sport, Study, Home, Health)

Factory pattern implementation

Queue-based history (100 items max)

JSON persistence

Full test suite (7 tests)

Statistics tracking

Acknowledgments
Inspired by productivity apps and random task generators

Built with Python and OOP principles

Thanks to all contributors and testers