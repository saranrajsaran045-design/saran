"""Flask web UI for voice assistant"""
from flask import Flask, render_template, request, jsonify
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

app = Flask(__name__)

# Lazy imports to avoid loading voice on startup
_assistant = None
_parser = None

def get_assistant():
    global _assistant
    if _assistant is None:
        from assistant import VoiceAssistant
        _assistant = VoiceAssistant()
    return _assistant

def get_parser():
    global _parser
    if _parser is None:
        from brain.commands import CommandParser
        _parser = CommandParser()
    return _parser

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/api/status')
def status():
    """Get assistant status"""
    try:
        assistant = get_assistant()
        return jsonify(assistant.get_status())
    except Exception as e:
        return jsonify({'status': 'error', 'error': str(e)})

@app.route('/api/command', methods=['POST'])
def command():
    """Execute a command from web UI"""
    data = request.get_json()
    text = data.get('command', '')

    try:
        assistant = get_assistant()
        response = assistant.process_command(text)
        return jsonify({'response': response, 'command': text})
    except Exception as e:
        return jsonify({'response': f'Error: {e}', 'command': text})

@app.route('/api/notes')
def notes():
    """Get all notes"""
    try:
        from skills.notes import load_notes
        return jsonify(load_notes())
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/todos')
def todos():
    """Get all todos"""
    try:
        from skills.todos import load_todos
        return jsonify(load_todos())
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/files')
def files():
    """List files in directory"""
    try:
        from skills.files import list as list_files
        path = request.args.get('path', None)
        result = list_files(path)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/media/<action>', methods=['POST'])
def media_control(action):
    """Control media playback"""
    try:
        from skills import media
        if action == 'play':
            return jsonify({'result': media.play()})
        elif action == 'pause':
            return jsonify({'result': media.pause()})
        elif action == 'next':
            return jsonify({'result': media.next()})
        elif action == 'previous':
            return jsonify({'result': media.previous()})
        elif action == 'mute':
            return jsonify({'result': media.mute()})
        elif action == 'unmute':
            return jsonify({'result': media.unmute()})
        elif action == 'volume_up':
            return jsonify({'result': media.volume_up()})
        elif action == 'volume_down':
            return jsonify({'result': media.volume_down()})
        else:
            return jsonify({'error': f'Unknown action: {action}'})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/system/<action>', methods=['POST'])
def system_control(action):
    """System control actions"""
    try:
        from skills import system
        if action == 'screenshot':
            return jsonify({'result': system.screenshot()})
        elif action == 'lock':
            return jsonify({'result': system.lock()})
        elif action == 'shutdown':
            return jsonify({'result': system.shutdown()})
        elif action == 'restart':
            return jsonify({'result': system.restart()})
        elif action == 'volume_up':
            return jsonify({'result': system.volume_up()})
        elif action == 'volume_down':
            return jsonify({'result': system.volume_down()})
        elif action == 'status':
            return jsonify({'result': system.status()})
        else:
            return jsonify({'error': f'Unknown action: {action}'})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/search', methods=['POST'])
def web_search():
    """Web search"""
    try:
        from skills import web
        data = request.get_json()
        query = data.get('query', '')
        result = web.search(query)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/weather', methods=['GET'])
def get_weather():
    """Get weather"""
    try:
        from skills import web
        location = request.args.get('location', None)
        result = web.weather(location)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/add_note', methods=['POST'])
def api_add_note():
    """Add a new note"""
    try:
        from skills.notes import add as add_note
        data = request.get_json()
        content = data.get('content', '')
        result = add_note(content)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/add_todo', methods=['POST'])
def api_add_todo():
    """Add a new todo"""
    try:
        from skills.todos import add as add_todo
        data = request.get_json()
        task = data.get('task', '')
        result = add_todo(task)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/complete_todo', methods=['POST'])
def api_complete_todo():
    """Mark todo as complete"""
    try:
        from skills.todos import complete as complete_todo
        data = request.get_json()
        index = data.get('index', 0)
        result = complete_todo(index)
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)})

def start_web_ui():
    """Start the Flask web server"""
    print("Starting web UI at http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)

if __name__ == '__main__':
    start_web_ui()