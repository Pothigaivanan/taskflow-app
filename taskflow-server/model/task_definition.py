from pydantic import BaseModel, Field, field_validator

class TaskDefinition(BaseModel):
    task_name : str = Field(...,min_length=5)
    description: str = Field(...,)
    is_enabled: bool = True

    @field_validator("task_name")
    @classmethod
    def task_name_validation(cls, value):
        if value is None:
            raise ValueError("Name cannot be none")
        if not value.strip():
            raise ValueError("Invalid task name whitespace is not allowed")
        return value