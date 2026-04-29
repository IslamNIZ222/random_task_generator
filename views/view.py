from typing import List, Optional
from models.task import Task

class View:
    """Console view for user interaction"""
    
    @staticmethod
    def display_banner():
        """Display welcome banner"""
        print("=" * 60)
        print("RANDOM TASK GENERATOR - Never Be Bored Again!")
        print("=" * 60)
    
    @staticmethod
    def display_menu():
        """Display main menu"""
        print("\n" + "-" * 60)
        print("MAIN MENU:")
        print("1. Generate random task")
        print("2. Generate task by type")
        print("3. Generate task by difficulty")
        print("4. View all tasks")
        print("5. View task history (queue)")
        print("6. Filter tasks by type")
        print("7. Filter tasks by difficulty")
        print("8. Add custom task")
        print("9. Mark task as completed")
        print("10. Save and exit")
        print("-" * 60)
    
    @staticmethod
    def display_tasks(tasks: List[Task], title: str = "Tasks"):
        """Display list of tasks"""
        if not tasks:
            print(f"\nNo tasks found in {title}")
            return
        
        print(f"\n{title} ({len(tasks)} tasks):")
        print("-" * 60)
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print("-" * 60)
    
    @staticmethod
    def display_task_details(task: Task):
        """Display detailed task information"""
        print(task.get_info())
    
    @staticmethod
    def display_history(history: List[Task], max_display: int = 20):
        """Display task history (queue)"""
        if not history:
            print("\nNo tasks generated yet!")
            return
        
        print(f"\nTask History (Last {min(len(history), max_display)} of {len(history)} tasks):")
        print("-" * 60)
        
        # Display most recent first (reverse order)
        for i, task in enumerate(reversed(history[-max_display:]), 1):
            print(f"{i}. {task}")
        print("-" * 60)
    
    @staticmethod
    def get_input(prompt: str) -> str:
        """Get user input"""
        return input(prompt).strip()
    
    @staticmethod
    def get_task_details():
        """Get custom task details from user"""
        print("\n--- ADD CUSTOM TASK ---")
        description = View.get_input("Task description: ")
        return description
    
    @staticmethod
    def display_message(message: str, is_error: bool = False):
        """Display message to user"""
        prefix = "ERROR" if is_error else "SUCCESS"
        print(f"\n[{prefix}] {message}")
    
    @staticmethod
    def display_generation_result(task: Task):
        """Display generated task with celebration"""
        print("\n" + "🎉" * 15)
        print("YOUR RANDOM TASK IS:")
        print("🎉" * 15)
        print(f"\n{task}")
        print(f"\nDifficulty: {task.difficulty}")
        print("\nGood luck and have fun!")
        print("=" * 50)
    
    @staticmethod
    def display_statistics(total_tasks: int, completed_tasks: int, history_size: int):
        """Display task statistics"""
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        print("\n" + "=" * 50)
        print("STATISTICS:")
        print(f"Total tasks: {total_tasks}")
        print(f"Completed tasks: {completed_tasks}")
        print(f"Completion rate: {completion_rate:.1f}%")
        print(f"History size: {history_size}")
        print("=" * 50)