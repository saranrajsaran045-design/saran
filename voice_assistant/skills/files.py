"""File management skills"""
import os
import shutil
from pathlib import Path
import json

CONFIG_PATH = Path(__file__).parent.parent / "config.json"

def get_last_directory():
    try:
        with open(CONFIG_PATH) as f:
            config = json.load(f)
        return config.get('last_directory', str(Path.home()))
    except:
        return str(Path.home())

def set_last_directory(path):
    try:
        with open(CONFIG_PATH) as f:
            config = json.load(f)
        config['last_directory'] = path
        with open(CONFIG_PATH, 'w') as f:
            json.dump(config, f)
    except:
        pass

def list(path=None):
    """List files and folders in directory"""
    if not path:
        path = get_last_directory()

    try:
        items = os.listdir(path)
        folders = [f for f in items if os.path.isdir(os.path.join(path, f))]
        files = [f for f in items if os.path.isfile(os.path.join(path, f))]

        result = f"Contents of {path}:\n"
        result += f"Folders ({len(folders)}): {', '.join(folders[:20])}"
        if len(folders) > 20:
            result += f" ... and {len(folders) - 20} more"
        result += f"\nFiles ({len(files)}): {', '.join(files[:20])}"
        if len(files) > 20:
            result += f" ... and {len(files) - 20} more"

        set_last_directory(path)
        return result
    except Exception as e:
        return f"Error listing directory: {e}"

def create_folder(name, path=None):
    """Create a new folder"""
    if not path:
        path = get_last_directory()

    try:
        folder_path = os.path.join(path, name)
        os.makedirs(folder_path, exist_ok=True)
        return f"Created folder: {name}"
    except Exception as e:
        return f"Error creating folder: {e}"

def create_file(name, path=None):
    """Create a new file"""
    if not path:
        path = get_last_directory()

    try:
        file_path = os.path.join(path, name)
        with open(file_path, 'w') as f:
            pass
        return f"Created file: {name}"
    except Exception as e:
        return f"Error creating file: {e}"

def delete_folder(name, path=None):
    """Delete a folder"""
    if not path:
        path = get_last_directory()

    try:
        folder_path = os.path.join(path, name)
        if os.path.isdir(folder_path):
            shutil.rmtree(folder_path)
            return f"Deleted folder: {name}"
        return f"Folder not found: {name}"
    except Exception as e:
        return f"Error deleting folder: {e}"

def delete_file(name, path=None):
    """Delete a file"""
    if not path:
        path = get_last_directory()

    try:
        file_path = os.path.join(path, name)
        if os.path.isfile(file_path):
            os.remove(file_path)
            return f"Deleted file: {name}"
        return f"File not found: {name}"
    except Exception as e:
        return f"Error deleting file: {e}"

def move_file(name, dest, path=None):
    """Move a file or folder"""
    if not path:
        path = get_last_directory()

    try:
        src = os.path.join(path, name)
        dst = os.path.join(dest, name)
        shutil.move(src, dst)
        return f"Moved {name} to {dest}"
    except Exception as e:
        return f"Error moving file: {e}"

def copy_file(name, dest, path=None):
    """Copy a file or folder"""
    if not path:
        path = get_last_directory()

    try:
        src = os.path.join(path, name)
        dst = os.path.join(dest, name)
        if os.path.isfile(src):
            shutil.copy2(src, dst)
        else:
            shutil.copytree(src, dst)
        return f"Copied {name} to {dest}"
    except Exception as e:
        return f"Error copying: {e}"

def search(query, path=None):
    """Search for files matching query"""
    if not path:
        path = get_last_directory()

    try:
        results = []
        for root, dirs, files in os.walk(path):
            for name in dirs + files:
                if query.lower() in name.lower():
                    full_path = os.path.join(root, name)
                    results.append(full_path)
            if len(results) > 50:
                break

        if not results:
            return f"No files found matching: {query}"

        result = f"Found {len(results)} results for '{query}':\n"
        result += "\n".join(results[:20])
        if len(results) > 20:
            result += f"\n... and {len(results) - 20} more"

        return result
    except Exception as e:
        return f"Error searching: {e}"

def go_to_folder(name):
    """Change current directory"""
    try:
        if os.path.isdir(name):
            os.chdir(name)
            set_last_directory(name)
            return f"Changed directory to: {name}"
        elif os.path.isdir(os.path.join(get_last_directory(), name)):
            new_path = os.path.join(get_last_directory(), name)
            set_last_directory(new_path)
            return f"Changed directory to: {new_path}"
        return f"Directory not found: {name}"
    except Exception as e:
        return f"Error: {e}"