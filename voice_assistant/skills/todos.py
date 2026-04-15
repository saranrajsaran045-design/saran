"""Todo management skills"""
import json
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).parent.parent / "data"
TODOS_FILE = DATA_DIR / "todos.json"

def ensure_file():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not TODOS_FILE.exists():
        with open(TODOS_FILE, 'w') as f:
            json.dump([], f)

def load_todos():
    ensure_file()
    try:
        with open(TODOS_FILE) as f:
            return json.load(f)
    except:
        return []

def save_todos(todos):
    ensure_file()
    with open(TODOS_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

def add(task):
    """Add a new todo"""
    todos = load_todos()
    todo = {
        'id': len(todos) + 1,
        'task': task,
        'completed': False,
        'created': datetime.now().isoformat()
    }
    todos.append(todo)
    save_todos(todos)
    return f"Added todo: {task}"

def list():
    """List all todos"""
    todos = load_todos()
    if not todos:
        return "No todos. Say 'add todo [task]' to create one."

    pending = [t for t in todos if not t['completed']]
    completed = [t for t in todos if t['completed']]

    result = f"You have {len(pending)} pending todos:\n"
    for todo in pending[-10:]:
        result += f"  ☐ {todo['id']}. {todo['task']}\n"

    if completed:
        result += f"\n{len(completed)} completed:\n"
        for todo in completed[-5:]:
            result += f"  ☑ {todo['id']}. {todo['task']}\n"

    return result.strip()

def complete(index):
    """Mark a todo as complete"""
    todos = load_todos()

    try:
        idx = int(index)
        for todo in todos:
            if todo['id'] == idx:
                todo['completed'] = True
                save_todos(todos)
                return f"Completed: {todo['task']}"
    except:
        for todo in todos:
            if index.lower() in todo['task'].lower():
                todo['completed'] = True
                save_todos(todos)
                return f"Completed: {todo['task']}"

    return f"Could not find todo: {index}"

def delete(index=None):
    """Delete a todo"""
    todos = load_todos()

    if not index:
        return "Please specify which todo to delete"

    try:
        idx = int(index)
        todos = [t for t in todos if t['id'] != idx]
    except:
        todos = [t for t in todos if index.lower() not in t['task'].lower()]

    save_todos(todos)
    return "Deleted todo"

def delete_todo(index):
    """Delete a todo (alias for delete)"""
    return delete(index)

def list(index=None):
    """List all todos"""
    todos = load_todos()
    if not todos:
        return "No todos. Say 'add todo [task]' to create one."

    pending = [t for t in todos if not t['completed']]
    completed = [t for t in todos if t['completed']]

    result = f"You have {len(pending)} pending todos:\n"
    for todo in pending[-10:]:
        result += f"  ☐ {todo['id']}. {todo['task']}\n"

    if completed:
        result += f"\n{len(completed)} completed:\n"
        for todo in completed[-5:]:
            result += f"  ☑ {todo['id']}. {todo['task']}\n"

    return result.strip()