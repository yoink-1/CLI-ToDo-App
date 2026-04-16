tasks = []

def add_task(task):
    tasks.append({"task": task, "done": False})

def list_tasks():
    for i, t in enumerate(tasks):
        status = "✔️" if t["done"] else "❌"
        print(f"{i+1}. {t['task']} [{status}]")

def complete_task(index):
    tasks[index]["done"] = True

def delete_task(index):
    tasks.pop(index)

# Demo
add_task("Gym")
add_task("Assignment")
complete_task(0)
list_tasks()
