"""Notes and todos skills"""
import json
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).parent.parent / "data"
NOTES_FILE = DATA_DIR / "notes.json"
TODOS_FILE = DATA_DIR / "todos.json"

def ensure_files():
    """Ensure data files exist"""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not NOTES_FILE.exists():
        with open(NOTES_FILE, 'w') as f:
            json.dump([], f)
    if not TODOS_FILE.exists():
        with open(TODOS_FILE, 'w') as f:
            json.dump([], f)

def load_notes():
    ensure_files()
    try:
        with open(NOTES_FILE) as f:
            return json.load(f)
    except:
        return []

def save_notes(notes):
    ensure_files()
    with open(NOTES_FILE, 'w') as f:
        json.dump(notes, f, indent=2)

def load_todos():
    ensure_files()
    try:
        with open(TODOS_FILE) as f:
            return json.load(f)
    except:
        return []

def save_todos(todos):
    ensure_files()
    with open(TODOS_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

# ===== NOTE FUNCTIONS =====

def add(content):
    """Add a new note"""
    notes = load_notes()
    note = {
        'id': len(notes) + 1,
        'content': content,
        'created': datetime.now().isoformat()
    }
    notes.append(note)
    save_notes(notes)
    return f"Added note: {content[:50]}"

def list_notes():
    """List all notes"""
    notes = load_notes()
    if not notes:
        return "No notes found. Say 'add note [content]' to create one."

    result = f"You have {len(notes)} notes:\n"
    for note in notes[-10:]:  # Show last 10
        content = note['content'][:60] + ('...' if len(note['content']) > 60 else '')
        result += f"  {note['id']}. {content}\n"
    return result.strip()

def delete(content=None, note_id=None):
    """Delete a note by ID or content"""
    notes = load_notes()
    if not notes:
        return "No notes to delete"

    if note_id:
        notes = [n for n in notes if n['id'] != note_id]
    elif content:
        # Delete by content match
        notes = [n for n in notes if content.lower() not in n['content'].lower()]
    else:
        return "Please specify which note to delete"

    save_notes(notes)
    return "Deleted note"

# ===== TODO FUNCTIONS =====

def add_todo(task):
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

def list_todos():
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

    # Try to parse index as number
    try:
        idx = int(index)
        for todo in todos:
            if todo['id'] == idx:
                todo['completed'] = True
                save_todos(todos)
                return f"Completed: {todo['task']}"
    except:
        # Try to match by task text
        for todo in todos:
            if index.lower() in todo['task'].lower():
                todo['completed'] = True
                save_todos(todos)
                return f"Completed: {todo['task']}"

    return f"Could not find todo: {index}"

def delete_todo(index):
    """Delete a todo"""
    todos = load_todos()

    try:
        idx = int(index)
        todos = [t for t in todos if t['id'] != idx]
        save_todos(todos)
        return f"Deleted todo #{idx}"
    except:
        todos = [t for t in todos if index.lower() not in t['task'].lower()]
        save_todos(todos)
        return "Deleted matching todos"

# Aliases for command parser (notes)
def add_note_cmd(**kwargs):
    return add(kwargs.get('content', ''))

def list_notes_cmd(**kwargs):
    return list_notes()

def delete_note_cmd(**kwargs):
    return delete(kwargs.get('content'), kwargs.get('note_id'))

# Aliases for command parser (todos)
def add_todo_cmd(**kwargs):
    return add_todo(kwargs.get('task', ''))

def list_todos_cmd(**kwargs):
    return list_todos()

def complete_todo_cmd(**kwargs):
    return complete(kwargs.get('index', 0))

def delete_todo_cmd(**kwargs):
    return delete_todo(kwargs.get('index', ''))