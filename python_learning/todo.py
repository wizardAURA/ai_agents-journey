import json
import sys

FILE_NAME = "tasks.json"
try:
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        tasks = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    tasks = []
   
if len(sys.argv) < 2:
    print("Usage: python todo.py <task>")
else:
    command = sys.argv[1]

    if command == "List":
        if not tasks:
            print("no tasks available")
        else:
            for task in tasks:
                print(f"{task['id']}: {task['title']}")
    elif command == "Add":
        if len(sys.argv)<3 or not sys.argv[2].strip():
            print("Please provide a task title.")
        else:
            new_id= 1 if not tasks else max(task['id'] for task in tasks)+1 
            tasks.append({"id":new_id , "title" : sys.argv[2].strip(),"done": False })
            with open(FILE_NAME, "w", encoding="utf-8") as f:
                json.dump(tasks, f, indent=2)
        print(f'Added task #{new_id}')
    elif command == "Done":
        if len(sys.argv)<3 or not sys.argv[2].isdigit():
            print("please provide a valid task ID")
        else:
            task_id = int(sys.argv[2])
            found = False
            for task in tasks:
                if task['id'] == task_id:
                    task['done'] = True
                    found = True
                    break
            if found: 
                with open(FILE_NAME,"w", encoding="utf-8") as f:
                    json.dump(tasks, f, indent=2)
                print(f"Marked task #{task_id} as done.")
    
    elif command == "Delete":
        if len(sys.argv) < 3:
         print("Please provide a task ID: python todo.py delete <id>")
        else:
            try:
                task_id = int(sys.argv[2])
            except ValueError:
                print("Invalid task ID. Please provide a numeric value.")
            else:
                remaining_tasks=[task for task in tasks if task['id']!= task_id]
                if len(remaining_tasks) <len(tasks):
                    with open(FILE_NAME, "w", encoding="utf-8") as f:
                        json.dump(remaining_tasks, f, indent=2)
                    print(f"Deleted task #{task_id}.")
       
    else:
        print("Unknown command. Use 'List' or 'Add'.")

