from flask import Flask, render_template, request, jsonify
from .calendar_manager import CalendarManager
from datetime import datetime
import json

app = Flask(__name__, template_folder='../templates')
cm = CalendarManager()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/meetings', methods=['GET'])
def get_meetings():
    return jsonify(cm.meetings)

@app.route('/api/meetings', methods=['POST'])
def add_meeting():
    data = request.json
    try:
        cm.add_meeting(
            title=data.get('title'),
            date_time=data.get('date_time'),
            duration=int(data.get('duration', 60)),
            location=data.get('location', ''),
            notes=data.get('notes', ''),
            link=data.get('link', '')
        )
        return jsonify({'status': 'success', 'meetings': cm.meetings}), 201
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/meetings/<int:meeting_id>', methods=['DELETE'])
def delete_meeting(meeting_id):
    try:
        cm.delete_meeting(meeting_id)
        return jsonify({'status': 'success', 'meetings': cm.meetings})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/api/search', methods=['GET'])
def search_meetings():
    keyword = request.args.get('q', '')
    results = cm.search_meetings(keyword)
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
