
import sys
from tasks_model import Task, TodoManager

manager = TodoManager()

manager.load_tasks()
   
if len(sys.argv) < 2:
    print("Usage: python todo.py <task>")
else:
    command = sys.argv[1]

    if command == "List":
        if not manager.tasks:
            print("no tasks available")
        else:
            for task in manager.tasks:
                print(f"{task.id}: {task.title}")
    elif command =="Add":
        if len(sys.argv) < 3:
            print("Usage: python todo.py Add <title> [description]")
        else:   
            try:
                new_task = manager.add_task(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
                print(f"Task added: {new_task.id}: {new_task.title}")
            except ValueError as e:
                print(e)
    elif command == "Complete":
        if len(sys.argv) < 3:
            print("Usage: python todo.py Complete <task_id>")
        else:
            try:
                task_id = int(sys.argv[2])
            except ValueError:
                print("Task ID must be an integer.")
                sys.exit(1)
            if manager.complete_task(task_id):
                print(f"Task {task_id} marked as complete.")
            else:
                print(f"Task {task_id} not found.")
                

    elif command == "Delete":
       
        if len(sys.argv) < 3:
            print("Usage: python todo.py Delete <task_id>")
        else:
            try:
                task_id = int(sys.argv[2])
            except ValueError:
                print("Task ID must be an integer.")
                sys.exit(1)
            if manager.delete_task(task_id):
                print(f"Task {task_id} deleted.")
            else:
                print(f"Task {task_id} not found.")
    else:
      print(f"Unknown command: {command}")
       


