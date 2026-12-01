from tasks_model import Task, TodoManager
import pytest
def test_add_task(tmp_path):
    file_path = str(tmp_path / "tasks.json")
    manager = TodoManager(file_name=file_path)
    task = manager.add_task("Test Task", "This is a test task.")

    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "This is a test task."   
    assert task.done is False
    assert len(manager.tasks) == 1

def test_add_task_with_empty_title(tmp_path):
    file_path = str(tmp_path / "tasks.json")
    manager = TodoManager(file_name=file_path)
    with pytest.raises(ValueError):
        manager.add_task("", "This task has no title.")
def test_complete_task(tmp_path):
    file_path = str(tmp_path / "tasks.json")
    manager = TodoManager(file_name=file_path)
    task = manager.add_task("Complete Task", "This task will be completed.")
    result = manager.complete_task(task.id)

    assert result is True
    assert task.done is True
def test_delete_task(tmp_path):
    file_path = str(tmp_path / "tasks.json")
    manager = TodoManager(file_name=file_path)
    task = manager.add_task("Delete Task", "This task will be deleted.")
    result = manager.delete_task(task.id)

    assert result is True
    assert len(manager.tasks) == 0

def test_load_tasks(tmp_path):
    file_path = str(tmp_path / "tasks.json")
    manager = TodoManager(file_name=file_path)
    manager.add_task("Load Task 1", "First task.")
    manager.add_task("Load Task 2", "Second task.")

    new_manager = TodoManager(file_name=file_path)
    assert len(new_manager.tasks) == 2
    assert new_manager.tasks[0].title == "Load Task 1"
    assert new_manager.tasks[1].title == "Load Task 2"