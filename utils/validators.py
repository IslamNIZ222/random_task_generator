from typing import Optional, List

class Validator:
    """Input validation utilities"""
    
    @staticmethod
    def validate_description(description: str) -> bool:
        """Validate task description"""
        if not description or not description.strip():
            print("Error: Description cannot be empty!")
            return False
        if len(description.strip()) < 5:
            print("Error: Description must be at least 5 characters!")
            return False
        if len(description.strip()) > 200:
            print("Error: Description too long (max 200 characters)!")
            return False
        return True
    
    @staticmethod
    def validate_task_type(task_type: str, available_types: List[str]) -> bool:
        """Validate task type"""
        if not task_type or not task_type.strip():
            print("Error: Task type cannot be empty!")
            return False
        
        task_type_upper = task_type.upper()
        if task_type_upper not in [t.upper() for t in available_types]:
            print(f"Error: Unknown task type '{task_type}'. Available: {', '.join(available_types)}")
            return False
        return True
    
    @staticmethod
    def validate_difficulty(difficulty: str) -> bool:
        """Validate difficulty level"""
        valid_difficulties = ['EASY', 'MEDIUM', 'HARD']
        
        if not difficulty or not difficulty.strip():
            print("Error: Difficulty cannot be empty!")
            return False
        
        difficulty_upper = difficulty.upper()
        if difficulty_upper not in valid_difficulties:
            print(f"Error: Invalid difficulty. Available: {', '.join(valid_difficulties)}")
            return False
        return True
    
    @staticmethod
    def validate_choice(choice: str, max_options: int) -> Optional[int]:
        """Validate menu choice"""
        try:
            choice_num = int(choice)
            if 1 <= choice_num <= max_options:
                return choice_num
            else:
                print(f"Error: Please enter a number between 1 and {max_options}")
                return None
        except ValueError:
            print("Error: Please enter a valid number!")
            return None
    
    @staticmethod
    def validate_positive_number(value: str) -> Optional[int]:
        """Validate positive integer"""
        try:
            num = int(value)
            if num <= 0:
                print("Error: Number must be greater than 0!")
                return None
            return num
        except ValueError:
            print("Error: Please enter a valid number!")
            return None