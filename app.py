from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

FEEDBACKS = []

@app.route('/')
def index():
    return render_template('index.html', title='Feedback Panel')

@app.post('/api/feedback')
def submit_feedback():
    data = request.get_json(force=True) or {}
    name = (data.get('name') or '').strip()
    message = (data.get('message') or '').strip()
    if not name or not message:
        return jsonify({'error': 'Name and message required'}), 400
    FEEDBACKS.append({'name': name, 'message': message})
    return jsonify({'ok': True})

@app.get('/api/feedbacks')
def list_feedbacks():
    return jsonify(FEEDBACKS)

if __name__ == '__main__':
    app.run(debug=True)
