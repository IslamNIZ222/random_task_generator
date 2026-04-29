from collections import deque
from typing import List, Optional
from models.task import Task
from views.view import View
from storage.json_storage import JSONStorage
from factories.task_factory import TaskFactory
from utils.validators import Validator

class Controller:
    """Main controller for the application"""
    
    def __init__(self):
        self.tasks: List[Task] = []
        self.history: deque = deque(maxlen=100)  # Queue for history (max 100 items)
        self.view = View()
        self.storage = JSONStorage()
    
    def run(self):
        """Main application loop"""
        self.view.display_banner()
        self.load_data()
        
        while True:
            self.view.display_menu()
            choice = self.view.get_input("Choose option (1-10): ")
            
            if choice == '1':
                self.generate_random_task()
            elif choice == '2':
                self.generate_task_by_type()
            elif choice == '3':
                self.generate_task_by_difficulty()
            elif choice == '4':
                self.view_all_tasks()
            elif choice == '5':
                self.view_history()
            elif choice == '6':
                self.filter_by_type()
            elif choice == '7':
                self.filter_by_difficulty()
            elif choice == '8':
                self.add_custom_task()
            elif choice == '9':
                self.mark_task_completed()
            elif choice == '10':
                if self.save_and_exit():
                    break
            else:
                self.view.display_message("Invalid choice! Please select 1-10.", True)
    
    def load_data(self):
        """Load data from JSON storage"""
        self.tasks, history_tasks = self.storage.load_tasks()
        self.history = deque(history_tasks, maxlen=100)
    
    def save_data(self) -> bool:
        """Save data to JSON storage"""
        return self.storage.save_tasks(self.tasks, list(self.history))
    
    def save_and_exit(self) -> bool:
        """Save data before exit"""
        if self.tasks or self.history:
            save_choice = self.view.get_input("Save before exit? (y/n): ").lower()
            if save_choice == 'y':
                if self.save_data():
                    self.view.display_message("Data saved successfully!")
                else:
                    self.view.display_message("Failed to save data!", True)
        
        self.view.display_statistics(len(self.tasks), 
                                    sum(1 for t in self.tasks if t.completed),
                                    len(self.history))
        self.view.display_message("Goodbye!")
        return True
    
    def add_to_history(self, task: Task):
        """Add task to history queue"""
        self.history.append(task)
        self.view.display_message(f"Task added to history (Queue size: {len(self.history)})")
    
    def generate_random_task(self):
        """Generate a completely random task"""
        task = TaskFactory.generate_random_task()
        self.tasks.append(task)
        self.add_to_history(task)
        self.view.display_generation_result(task)
        self.save_data()
    
    def generate_task_by_type(self):
        """Generate task of specific type"""
        print(f"\nAvailable types: {', '.join(TaskFactory.get_task_types())}")
        task_type = self.view.get_input("Enter task type: ").upper()
        
        if Validator.validate_task_type(task_type, TaskFactory.get_task_types()):
            try:
                task = TaskFactory.generate_task_by_type(task_type)
                self.tasks.append(task)
                self.add_to_history(task)
                self.view.display_generation_result(task)
                self.save_data()
            except ValueError as e:
                self.view.display_message(str(e), True)
    
    def generate_task_by_difficulty(self):
        """Generate task with specific difficulty"""
        print(f"\nAvailable difficulties: {', '.join(TaskFactory.get_difficulties())}")
        difficulty = self.view.get_input("Enter difficulty: ").upper()
        
        if Validator.validate_difficulty(difficulty):
            try:
                task = TaskFactory.generate_task_by_difficulty(difficulty)
                self.tasks.append(task)
                self.add_to_history(task)
                self.view.display_generation_result(task)
                self.save_data()
            except ValueError as e:
                self.view.display_message(str(e), True)
    
    def view_all_tasks(self):
        """Display all tasks"""
        if not self.tasks:
            self.view.display_message("No tasks generated yet! Generate some tasks first.")
            return
        
        self.view.display_tasks(self.tasks, "All Tasks")
        
        # Show completion stats
        completed = sum(1 for t in self.tasks if t.completed)
        self.view.display_message(f"Completed: {completed}/{len(self.tasks)} tasks")
    
    def view_history(self):
        """Display task history (queue)"""
        self.view.display_history(list(self.history))
    
    def filter_by_type(self):
        """Filter tasks by type"""
        if not self.tasks:
            self.view.display_message("No tasks to filter!")
            return
        
        print(f"\nAvailable types: {', '.join(TaskFactory.get_task_types())}")
        task_type = self.view.get_input("Enter task type to filter: ").upper()
        
        if Validator.validate_task_type(task_type, TaskFactory.get_task_types()):
            filtered = [t for t in self.tasks if t.type == task_type]
            if filtered:
                self.view.display_tasks(filtered, f"Tasks of type '{task_type}'")
            else:
                self.view.display_message(f"No tasks found of type '{task_type}'")
    
    def filter_by_difficulty(self):
        """Filter tasks by difficulty"""
        if not self.tasks:
            self.view.display_message("No tasks to filter!")
            return
        
        print(f"\nAvailable difficulties: {', '.join(TaskFactory.get_difficulties())}")
        difficulty = self.view.get_input("Enter difficulty to filter: ").upper()
        
        if Validator.validate_difficulty(difficulty):
            filtered = [t for t in self.tasks if t.difficulty == difficulty]
            if filtered:
                self.view.display_tasks(filtered, f"Tasks with difficulty '{difficulty}'")
            else:
                self.view.display_message(f"No tasks found with difficulty '{difficulty}'")
    
    def add_custom_task(self):
        """Add a custom task"""
        description = self.view.get_task_details()
        
        if not Validator.validate_description(description):
            return
        
        print(f"\nAvailable types: {', '.join(TaskFactory.get_task_types())}")
        task_type = self.view.get_input("Task type: ").upper()
        
        if not Validator.validate_task_type(task_type, TaskFactory.get_task_types()):
            return
        
        print(f"\nAvailable difficulties: {', '.join(TaskFactory.get_difficulties())}")
        difficulty = self.view.get_input("Difficulty (EASY/MEDIUM/HARD): ").upper()
        
        if not Validator.validate_difficulty(difficulty):
            return
        
        try:
            task = TaskFactory.create_task(task_type, description, difficulty)
            self.tasks.append(task)
            self.add_to_history(task)
            self.view.display_message(f"Custom task added successfully!")
            self.view.display_task_details(task)
            self.save_data()
        except ValueError as e:
            self.view.display_message(str(e), True)
    
    def mark_task_completed(self):
        """Mark a task as completed"""
        if not self.tasks:
            self.view.display_message("No tasks to mark as completed!")
            return
        
        self.view.display_tasks(self.tasks, "Select task to mark as completed")
        
        try:
            index = int(self.view.get_input("Enter task number: ")) - 1
            if 0 <= index < len(self.tasks):
                task = self.tasks[index]
                if not task.completed:
                    task.mark_completed()
                    self.view.display_message(f"Task marked as completed: {task.description}")
                    self.save_data()
                else:
                    self.view.display_message("Task already completed!", True)
            else:
                self.view.display_message("Invalid task number!", True)
        except ValueError:
            self.view.display_message("Please enter a valid number!", True)