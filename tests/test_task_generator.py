#!/usr/bin/env python3
"""
Test suite for Random Task Generator
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.task import Task, WorkTask, SportTask, StudyTask, HomeTask, HealthTask
from factories.task_factory import TaskFactory
from utils.validators import Validator
from collections import deque

def test_task_creation():
    """Test task creation"""
    print("\nTest 1: Task Creation")
    
    task = WorkTask("Complete project", "MEDIUM")
    assert task.description == "Complete project"
    assert task.type == "WORK"
    assert task.difficulty == "MEDIUM"
    assert task.completed == False
    
    task.mark_completed()
    assert task.completed == True
    
    print("OK: Task creation passed!")

def test_task_factory():
    """Test factory pattern"""
    print("\nTest 2: Task Factory")
    
    # Create specific task
    task = TaskFactory.create_task("STUDY", "Learn Python", "EASY")
    assert task.type == "STUDY"
    assert task.difficulty == "EASY"
    
    # Generate random task
    random_task = TaskFactory.generate_random_task()
    assert random_task.type in TaskFactory.get_task_types()
    assert random_task.difficulty in TaskFactory.get_difficulties()
    
    # Generate by type
    sport_task = TaskFactory.generate_task_by_type("SPORT")
    assert sport_task.type == "SPORT"
    
    # Generate by difficulty
    hard_task = TaskFactory.generate_task_by_difficulty("HARD")
    assert hard_task.difficulty == "HARD"
    
    print("OK: Factory tests passed!")

def test_validators():
    """Test input validators"""
    print("\nTest 3: Validator Tests")
    
    # Description validation
    assert Validator.validate_description("Valid task description") == True
    assert Validator.validate_description("") == False
    assert Validator.validate_description("123") == False
    
    # Difficulty validation
    assert Validator.validate_difficulty("EASY") == True
    assert Validator.validate_difficulty("MEDIUM") == True
    assert Validator.validate_difficulty("HARD") == True
    assert Validator.validate_difficulty("IMPOSSIBLE") == False
    
    # Choice validation
    assert Validator.validate_choice("3", 5) == 3
    assert Validator.validate_choice("10", 5) is None
    assert Validator.validate_choice("abc", 5) is None
    
    print("OK: Validator tests passed!")

def test_task_types():
    """Test different task types"""
    print("\nTest 4: Task Types")
    
    work = WorkTask("Work task", "MEDIUM")
    sport = SportTask("Sport task", "EASY")
    study = StudyTask("Study task", "HARD")
    home = HomeTask("Home task", "EASY")
    health = HealthTask("Health task", "MEDIUM")
    
    # Test polymorphism
    tasks = [work, sport, study, home, health]
    for task in tasks:
        assert hasattr(task, 'get_info')
        assert hasattr(task, 'mark_completed')
    
    # Test specific methods
    work.set_deadline("2024-12-31")
    sport.set_duration(30)
    study.set_topic("Python")
    home.set_location("Living room")
    health.set_reminder("Take medicine")
    
    assert work._deadline == "2024-12-31"
    assert sport._duration == 30
    assert study._topic == "Python"
    assert home._location == "Living room"
    assert health._reminder == "Take medicine"
    
    print("OK: Task types tests passed!")

def test_history_queue():
    """Test history as queue"""
    print("\nTest 5: History Queue")
    
    history = deque(maxlen=5)
    
    # Add items
    for i in range(7):
        history.append(f"Task {i}")
    
    # Should only keep last 5
    assert len(history) == 5
    assert "Task 0" not in history
    assert "Task 6" in history
    
    # Test FIFO behavior
    first_item = history[0]
    history.append("Task 7")
    assert first_item not in history
    
    print("OK: History queue tests passed!")

def test_edge_cases():
    """Test edge cases"""
    print("\nTest 6: Edge Cases")
    
    # Empty validation
    assert Validator.validate_description("") == False
    assert Validator.validate_difficulty("") == False
    
    # Very long description
    long_desc = "A" * 300
    assert Validator.validate_description(long_desc) == False
    
    # Valid description at limits
    min_desc = "A" * 5
    assert Validator.validate_description(min_desc) == True
    
    max_desc = "A" * 200
    assert Validator.validate_description(max_desc) == True
    
    # Task factory with invalid type
    try:
        TaskFactory.create_task("INVALID", "desc", "EASY")
        assert False, "Should raise error"
    except ValueError:
        pass
    
    print("OK: Edge cases tests passed!")

def test_serialization():
    """Test task serialization"""
    print("\nTest 7: Serialization")
    
    task = WorkTask("Test task", "MEDIUM")
    task_dict = task.to_dict()
    
    assert task_dict['description'] == "Test task"
    assert task_dict['type'] == "WORK"
    assert task_dict['difficulty'] == "MEDIUM"
    
    # Deserialize
    new_task = Task.from_dict(task_dict)
    assert new_task.description == "Test task"
    assert new_task.type == "WORK"
    
    print("OK: Serialization tests passed!")

def run_all_tests():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("RUNNING RANDOM TASK GENERATOR TESTS")
    print("=" * 60)
    
    tests = [
        test_task_creation,
        test_task_factory,
        test_validators,
        test_task_types,
        test_history_queue,
        test_edge_cases,
        test_serialization
    ]
    
    passed = 0
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"FAILED: {e}")
        except Exception as e:
            print(f"ERROR: {e}")
    
    print("\n" + "=" * 60)
    print(f"RESULTS: {passed}/{len(tests)} tests passed")
    print("=" * 60)
    
    return passed == len(tests)

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)