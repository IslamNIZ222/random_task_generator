from datetime import datetime
from typing import Dict, Any, Optional

class Task:
    """Base Task class with encapsulation"""
    
    def __init__(self, description: str, difficulty: str, task_id: Optional[int] = None):
        self._id = task_id if task_id is not None else id(self)
        self._description = description
        self._type = self.__class__.__name__.replace('Task', '').upper()
        self._difficulty = difficulty
        self._created_at = datetime.now().isoformat()
        self._completed = False
    
    @property
    def id(self) -> int:
        return self._id
    
    @property
    def description(self) -> str:
        return self._description
    
    @description.setter
    def description(self, value: str):
        from utils.validators import Validator
        if Validator.validate_description(value):
            self._description = value
    
    @property
    def type(self) -> str:
        return self._type
    
    @property
    def difficulty(self) -> str:
        return self._difficulty
    
    @difficulty.setter
    def difficulty(self, value: str):
        from utils.validators import Validator
        if Validator.validate_difficulty(value):
            self._difficulty = value
    
    @property
    def completed(self) -> bool:
        return self._completed
    
    def mark_completed(self) -> None:
        self._completed = True
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON"""
        return {
            'id': self._id,
            'description': self._description,
            'type': self._type,
            'difficulty': self._difficulty,
            'created_at': self._created_at,
            'completed': self._completed
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """Create task from dictionary"""
        task_type = data.get('type', 'WORK')
        task_classes = {
            'WORK': WorkTask,
            'SPORT': SportTask,
            'STUDY': StudyTask,
            'HOME': HomeTask,
            'HEALTH': HealthTask
        }
        
        task_class = task_classes.get(task_type, WorkTask)
        task = task_class(data['description'], data['difficulty'])
        task._id = data.get('id', id(task))
        task._created_at = data.get('created_at', datetime.now().isoformat())
        task._completed = data.get('completed', False)
        return task
    
    def __str__(self) -> str:
        status = "[DONE]" if self._completed else "[PENDING]"
        return f"{status} [{self._type}] {self._description} (Difficulty: {self._difficulty})"
    
    def get_info(self) -> str:
        """Get detailed task info"""
        return f"""
Task ID: {self._id}
Type: {self._type}
Description: {self._description}
Difficulty: {self._difficulty}
Created: {self._created_at}
Status: {'Completed' if self._completed else 'Pending'}
"""


class WorkTask(Task):
    """Work-related task"""
    
    def __init__(self, description: str, difficulty: str):
        super().__init__(description, difficulty)
        self._deadline: Optional[str] = None
    
    def set_deadline(self, deadline: str) -> None:
        self._deadline = deadline
    
    def get_info(self) -> str:
        base_info = super().get_info()
        if self._deadline:
            base_info += f"Deadline: {self._deadline}\n"
        return base_info


class SportTask(Task):
    """Sport/Exercise task"""
    
    def __init__(self, description: str, difficulty: str):
        super().__init__(description, difficulty)
        self._duration: Optional[int] = None
    
    def set_duration(self, minutes: int) -> None:
        self._duration = minutes
    
    def get_info(self) -> str:
        base_info = super().get_info()
        if self._duration:
            base_info += f"Duration: {self._duration} minutes\n"
        return base_info


class StudyTask(Task):
    """Study/Education task"""
    
    def __init__(self, description: str, difficulty: str):
        super().__init__(description, difficulty)
        self._topic: Optional[str] = None
    
    def set_topic(self, topic: str) -> None:
        self._topic = topic
    
    def get_info(self) -> str:
        base_info = super().get_info()
        if self._topic:
            base_info += f"Topic: {self._topic}\n"
        return base_info


class HomeTask(Task):
    """Home/Chore task"""
    
    def __init__(self, description: str, difficulty: str):
        super().__init__(description, difficulty)
        self._location: Optional[str] = None
    
    def set_location(self, location: str) -> None:
        self._location = location
    
    def get_info(self) -> str:
        base_info = super().get_info()
        if self._location:
            base_info += f"Location: {self._location}\n"
        return base_info


class HealthTask(Task):
    """Health/Wellness task"""
    
    def __init__(self, description: str, difficulty: str):
        super().__init__(description, difficulty)
        self._reminder: Optional[str] = None
    
    def set_reminder(self, reminder: str) -> None:
        self._reminder = reminder
    
    def get_info(self) -> str:
        base_info = super().get_info()
        if self._reminder:
            base_info += f"Reminder: {self._reminder}\n"
        return base_info