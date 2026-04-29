import random
from typing import List, Dict, Type, Optional
from models.task import Task, WorkTask, SportTask, StudyTask, HomeTask, HealthTask

class TaskFactory:
    """Factory pattern for creating different task types"""
    
    _task_types: Dict[str, Type[Task]] = {
        'WORK': WorkTask,
        'SPORT': SportTask,
        'STUDY': StudyTask,
        'HOME': HomeTask,
        'HEALTH': HealthTask
    }
    
    # Predefined task templates
    _task_templates: Dict[str, List[str]] = {
        'WORK': [
            "Complete project report",
            "Attend team meeting",
            "Review code changes",
            "Send weekly status email",
            "Prepare presentation",
            "Update documentation",
            "Fix reported bugs",
            "Conduct code review",
            "Plan next sprint",
            "Respond to client emails"
        ],
        'SPORT': [
            "Go for a 30-minute run",
            "Do 20 minutes of stretching",
            "Complete workout routine",
            "Go swimming",
            "Practice yoga",
            "Do 50 pushups",
            "Take a brisk walk",
            "Play tennis",
            "Go cycling",
            "Do strength training"
        ],
        'STUDY': [
            "Read 20 pages of book",
            "Complete online course module",
            "Practice coding problems",
            "Study foreign language",
            "Review lecture notes",
            "Write research summary",
            "Solve math exercises",
            "Watch educational video",
            "Prepare for exam",
            "Learn new technology"
        ],
        'HOME': [
            "Clean the kitchen",
            "Do laundry",
            "Vacuum rooms",
            "Water plants",
            "Take out trash",
            "Organize closet",
            "Wash dishes",
            "Dust furniture",
            "Change bed sheets",
            "Clean bathroom"
        ],
        'HEALTH': [
            "Drink 8 glasses of water",
            "Meditate for 10 minutes",
            "Get 8 hours of sleep",
            "Take vitamins",
            "Prepare healthy meal",
            "Practice deep breathing",
            "Go to doctor appointment",
            "Track daily calories",
            "Take a break from screens",
            "Do eye exercises"
        ]
    }
    
    _difficulty_levels: List[str] = ['EASY', 'MEDIUM', 'HARD']
    
    @classmethod
    def create_task(cls, task_type: str, description: str, difficulty: str) -> Task:
        """Create a specific task type"""
        task_type_upper = task_type.upper()
        if task_type_upper not in cls._task_types:
            raise ValueError(f"Unknown task type: {task_type}. Available: {list(cls._task_types.keys())}")
        
        difficulty_upper = difficulty.upper()
        if difficulty_upper not in cls._difficulty_levels:
            raise ValueError(f"Unknown difficulty: {difficulty}. Available: {cls._difficulty_levels}")
        
        task_class = cls._task_types[task_type_upper]
        return task_class(description, difficulty_upper)
    
    @classmethod
    def generate_random_task(cls) -> Task:
        """Generate a completely random task"""
        task_type = random.choice(list(cls._task_types.keys()))
        description = random.choice(cls._task_templates[task_type])
        difficulty = random.choice(cls._difficulty_levels)
        return cls.create_task(task_type, description, difficulty)
    
    @classmethod
    def generate_task_by_type(cls, task_type: str) -> Task:
        """Generate random task of specific type"""
        task_type_upper = task_type.upper()
        if task_type_upper not in cls._task_types:
            raise ValueError(f"Unknown task type: {task_type}")
        
        description = random.choice(cls._task_templates[task_type_upper])
        difficulty = random.choice(cls._difficulty_levels)
        return cls.create_task(task_type_upper, description, difficulty)
    
    @classmethod
    def generate_task_by_difficulty(cls, difficulty: str) -> Task:
        """Generate random task with specific difficulty"""
        difficulty_upper = difficulty.upper()
        if difficulty_upper not in cls._difficulty_levels:
            raise ValueError(f"Unknown difficulty: {difficulty}")
        
        task_type = random.choice(list(cls._task_types.keys()))
        description = random.choice(cls._task_templates[task_type])
        return cls.create_task(task_type, description, difficulty_upper)
    
    @classmethod
    def get_task_types(cls) -> List[str]:
        """Get list of available task types"""
        return list(cls._task_types.keys())
    
    @classmethod
    def get_difficulties(cls) -> List[str]:
        """Get list of available difficulties"""
        return cls._difficulty_levels.copy()
    
    @classmethod
    def add_custom_template(cls, task_type: str, description: str) -> None:
        """Add custom task template"""
        task_type_upper = task_type.upper()
        if task_type_upper not in cls._task_templates:
            cls._task_templates[task_type_upper] = []
        cls._task_templates[task_type_upper].append(description)
    
    @classmethod
    def get_templates(cls, task_type: Optional[str] = None) -> Dict[str, List[str]]:
        """Get task templates"""
        if task_type is not None:
            return {task_type.upper(): cls._task_templates.get(task_type.upper(), [])}
        return cls._task_templates.copy()