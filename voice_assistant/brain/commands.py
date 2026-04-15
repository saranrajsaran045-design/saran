"""Command parser - routes voice commands to skill modules"""
import re
from skills import files, system, notes, todos, web, media


class CommandParser:
    def __init__(self):
        self.commands = {
            'file': self.parse_file_command,
            'system': self.parse_system_command,
            'note': self.parse_note_command,
            'todo': self.parse_todo_command,
            'web': self.parse_web_command,
            'media': self.parse_media_command,
        }

    def parse(self, text):
        """Parse text command and return (skill, action, params)"""
        text = text.lower().strip()

        # File commands
        if any(word in text for word in ['folder', 'file', 'directory', 'list', 'delete', 'create', 'move', 'copy']):
            return self.parse_file_command(text)

        # Web commands (check website names before system 'open' to avoid app-not-found issues)
        known_sites = ['youtube', 'google', 'gmail', 'facebook', 'twitter', 'reddit', 'github', 'stackoverflow', 'netflix', 'spotify', 'amazon', 'wikipedia']
        if any(site in text for site in known_sites):
            return self.parse_web_command(text)

        # System commands
        if any(word in text for word in ['open', 'close', 'shutdown', 'restart', 'lock', 'volume', 'brightness', 'app']):
            return self.parse_system_command(text)

        # Note commands
        if any(word in text for word in ['note', 'reminder', 'remember']):
            return self.parse_note_command(text)

        # Todo commands
        if any(word in text for word in ['todo', 'task', 'do', 'check', 'complete', 'finish']):
            return self.parse_todo_command(text)

        # Web commands
        if any(word in text for word in ['search', 'google', 'weather', 'browse']):
            return self.parse_web_command(text)

        # Media commands
        if any(word in text for word in ['play', 'pause', 'music', 'video', 'next', 'previous', 'skip']):
            return self.parse_media_command(text)

        return None, "unknown", {'text': text}

    def parse_file_command(self, text):
        if 'list' in text and ('file' in text or 'folder' in text or 'directory' in text):
            return 'files', 'list', {}
        if 'create' in text and 'folder' in text:
            match = re.search(r'folder\s+(?:called\s+)?(\w+)', text)
            name = match.group(1) if match else 'new_folder'
            return 'files', 'create_folder', {'name': name}
        if 'create' in text and 'file' in text:
            match = re.search(r'file\s+(?:called\s+)?(\S+)', text)
            name = match.group(1) if match else 'new_file.txt'
            return 'files', 'create_file', {'name': name}
        if 'delete' in text and 'folder' in text:
            match = re.search(r'folder\s+(\S+)', text)
            name = match.group(1) if match else ''
            return 'files', 'delete_folder', {'name': name}
        if 'delete' in text and 'file' in text:
            match = re.search(r'file\s+(\S+)', text)
            name = match.group(1) if match else ''
            return 'files', 'delete_file', {'name': name}
        if 'search' in text:
            match = re.search(r'for\s+(.+)', text)
            query = match.group(1) if match else ''
            return 'files', 'search', {'query': query.strip()}
        return 'files', 'list', {}

    def parse_system_command(self, text):
        if 'open' in text:
            match = re.search(r'open\s+(\S+)', text)
            app = match.group(1) if match else ''
            return 'system', 'open_app', {'app': app}
        if 'close' in text:
            match = re.search(r'close\s+(\S+)', text)
            app = match.group(1) if match else ''
            return 'system', 'close_app', {'app': app}
        if 'shutdown' in text:
            return 'system', 'shutdown', {}
        if 'restart' in text:
            return 'system', 'restart', {}
        if 'lock' in text:
            return 'system', 'lock', {}
        if 'volume' in text:
            if 'increase' in text or 'up' in text:
                return 'system', 'volume_up', {}
            if 'decrease' in text or 'down' in text:
                return 'system', 'volume_down', {}
            match = re.search(r'volume\s+(\d+)', text)
            if match:
                return 'system', 'set_volume', {'level': int(match.group(1))}
        if 'reboot' in text or 'restart' in text:
            return 'system', 'restart', {}
        return 'system', 'status', {}

    def parse_note_command(self, text):
        if 'show' in text or 'list' in text or 'read' in text:
            return 'notes', 'list_notes', {}
        if 'add' in text or 'create' in text or 'new' in text:
            # Extract note content
            text = text.replace('add', '').replace('create', '').replace('new', '')
            text = text.replace('note', '').replace('reminder', '').replace('remember', '').strip()
            return 'notes', 'add', {'content': text}
        if 'delete' in text or 'remove' in text:
            return 'notes', 'delete', {'content': text}
        return 'notes', 'list_notes', {}

    def parse_todo_command(self, text):
        if 'show' in text or 'list' in text or 'read' in text:
            return 'todos', 'list_todos', {}
        if 'add' in text or 'create' in text or 'new' in text or 'todo' in text:
            text = text.replace('add', '').replace('create', '').replace('todo', '').replace('task', '').replace('do', '').strip()
            return 'todos', 'add', {'task': text}
        if 'complete' in text or 'check' in text or 'done' in text:
            match = re.search(r'(\d+)', text)
            if match:
                return 'todos', 'complete', {'index': match.group(1)}
            # Try to extract task name after complete/check/done
            for word in ['complete', 'check', 'done']:
                if word in text:
                    parts = text.split(word)
                    if len(parts) > 1:
                        task_part = parts[1].strip()
                        if task_part:
                            return 'todos', 'complete', {'index': task_part}
            return 'todos', 'list_todos', {}
        if 'delete' in text or 'remove' in text:
            match = re.search(r'(\d+)', text)
            if match:
                return 'todos', 'delete_todo', {'index': match.group(1)}
            return 'todos', 'delete_todo', {'index': text.strip()}
        return 'todos', 'list_todos', {}

    def parse_web_command(self, text):
        if 'search' in text:
            query = text.replace('search', '').replace('for', '').strip()
            return 'web', 'search', {'query': query}
        if 'weather' in text:
            return 'web', 'weather', {}
        if 'open' in text and any(site in text for site in ['youtube', 'google', 'gmail', 'facebook', 'twitter', 'reddit', 'github', 'stackoverflow', 'netflix', 'spotify', 'amazon', 'wikipedia']):
            # Extract website name
            sites = ['youtube', 'google', 'gmail', 'facebook', 'twitter', 'reddit', 'github', 'stackoverflow', 'netflix', 'spotify', 'amazon', 'wikipedia']
            for site in sites:
                if site in text:
                    return 'web', 'open_website', {'name': site}
        if 'open' in text and ('website' in text or 'url' in text):
            match = re.search(r'https?://\S+', text)
            if match:
                return 'web', 'open_url', {'url': match.group(0)}
        return 'web', 'search', {'query': text}

    def parse_media_command(self, text):
        if 'play' in text:
            return 'media', 'play', {}
        if 'pause' in text:
            return 'media', 'pause', {}
        if 'next' in text or 'skip' in text:
            return 'media', 'next', {}
        if 'previous' in text or 'back' in text:
            return 'media', 'previous', {}
        if 'mute' in text:
            return 'media', 'mute', {}
        if 'unmute' in text:
            return 'media', 'unmute', {}
        return 'media', 'status', {}


def execute_command(skill, action, params):
    """Execute a parsed command"""
    handlers = {
        'files': files,
        'system': system,
        'notes': notes,
        'todos': todos,
        'web': web,
        'media': media,
    }

    mod = handlers.get(skill)
    if not mod:
        return f"Unknown skill: {skill}"

    handler = getattr(mod, action, None)
    if not handler:
        return f"Unknown action: {action}"

    try:
        return handler(**params)
    except Exception as e:
        return f"Error: {str(e)}"