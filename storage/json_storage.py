import json
import os
from typing import List, Dict, Any, Optional
from models.task import Task
from factories.task_factory import TaskFactory

class JSONStorage:
    """Handle JSON save/load operations for tasks and history"""
    
    def __init__(self, filename: Optional[str] = None):
        if filename is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            self.filename = os.path.join(base_dir, 'data', 'tasks.json')
        else:
            self.filename = filename
        self._ensure_directory()
    
    def _ensure_directory(self) -> None:
        """Ensure data directory exists"""
        directory = os.path.dirname(self.filename)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")
    
    def save_tasks(self, tasks: List[Task], history: Optional[List[Task]] = None) -> bool:
        """Save tasks and history to JSON"""
        try:
            data = {
                'tasks': [task.to_dict() for task in tasks],
                'history': [task.to_dict() for task in history] if history else []
            }
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            print(f"Saved {len(tasks)} tasks and {len(history or [])} history entries")
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False
    
    def load_tasks(self) -> tuple:
        """Load tasks and history from JSON"""
        if not os.path.exists(self.filename):
            print("No saved data found. Starting fresh.")
            return [], []
        
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            tasks = [Task.from_dict(task_data) for task_data in data.get('tasks', [])]
            history = [Task.from_dict(hist_data) for hist_data in data.get('history', [])]
            
            print(f"Loaded {len(tasks)} tasks and {len(history)} history entries")
            return tasks, history
        except Exception as e:
            print(f"Error loading data: {e}")
            return [], []