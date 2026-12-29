import pytest
from service.task_definiton_service import TaskDefinitionService
from exceptions.exception import DuplicateTaskName, TaskNotFound
from model.task_definition import TaskDefinition

@pytest.fixture
def task_definition_service():
    a = TaskDefinitionService()
    return a 

def test_create_task(task_definition_service):
    result = task_definition_service.create_task(task_name="Azure health check", description="Health check description")
    assert result.task_name == "Azure health check"
    assert result is not None

def test_duplicate_create_task(task_definition_service):
    task_definition_service.create_task(task_name="Azure health check", description="Health check description")
    with pytest.raises(DuplicateTaskName):
        task_definition_service.create_task(task_name="Azure health check", description="Health check description")

@pytest.mark.parametrize("task_name",[None, " ", "", 123])
def test_invalid_input_task_name(task_name,):
    with pytest.raises(ValueError):
        TaskDefinition(task_name=task_name, description="Azure health status")

def test_invalid_task_name_length():
    with pytest.raises(ValueError):
        TaskDefinition(task_name="Azur",description="Azure health status")

def test_list_multiple_task(task_definition_service):
    task_definition_service.create_task(task_name="Azure health check", description="Health check description")
    task_definition_service.create_task(task_name="Storage Account check", description="Storage account status")
    result = task_definition_service.get_task()
    assert result[0].task_name == "Azure health check"
    assert result[1].is_enabled == True
    assert len(result) == 2
    assert isinstance(result, tuple)

def test_disabling_enabled_task(task_definition_service):
    task_definition_service.create_task(task_name="Azure health check", description="Health check description")
    task_definition_service.update_availability(task_name="Azure health check", availability=False)
    result = task_definition_service.get_task()
    assert result[0].is_enabled == False

def test_enabling_disabled_task(task_definition_service):
    task_definition_service.create_task(task_name="Azure health check", description="Health check description")
    task_definition_service.update_availability(task_name="Azure health check", availability=False)
    result = task_definition_service.get_task()
    assert result[0].is_enabled == False

    task_definition_service.update_availability(task_name="Azure health check", availability=True)
    result_1 = task_definition_service.get_task()
    assert result_1[0].is_enabled == True

def test_updating_non_existent_task(task_definition_service):
    task_definition_service.create_task(task_name="Azure health check", description="Health check description")
    with pytest.raises(TaskNotFound):
        task_definition_service.update_availability(task_name="Azure", availability=False)

def test_ensuring_updating_availability_not_impacting_other_task(task_definition_service):
    task_definition_service.create_task(task_name="Azure health check", description="Health check description")
    task_definition_service.create_task(task_name="Storage Account check", description="Storage account status")

    task_definition_service.update_availability(task_name="Storage Account check",availability=False)
    result = task_definition_service.get_task()
    assert result[0].is_enabled == True
    assert result[1].is_enabled == False