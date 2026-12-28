from model.task_definition import TaskDefinition
from exceptions.exception import DuplicateTaskName,TaskNotFound

class TaskDefinitionService:
    def __init__(self):
        self.task_definiton_list = []

    def create_task(self, task_name, description):
        for i in self.task_definiton_list:
            if i.task_name == task_name.strip():
                raise DuplicateTaskName("Task name already exist")
        task_data = TaskDefinition(task_name=task_name.strip(), description=description)
        self.task_definiton_list.append(task_data)
        return task_data

    def get_task(self):
        return self.task_definiton_list

    def update_availability(self, task_name, availability:bool):
        for i in self.task_definiton_list:
            if i.task_name == task_name:
                i.is_enabled = availability
                return f'Updated the availability of task'
        raise TaskNotFound("Task not found!")

a = TaskDefinitionService()
a.create_task("Azure health check", "health check description")
a.create_task("Storage account checj", "Storage account description")




a.update_availability("Azure health check", False)

print(a.get_task())