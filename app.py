# app.py - Flask dashboard to display incoming alerts
from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import logging, time, os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key'
socketio = SocketIO(app, cors_allowed_origins='*', async_mode='eventlet')

alerts = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/alert', methods=['POST'])
def alert():
    data = request.json
    if not data:
        return jsonify({'status':'bad request'}), 400
    data['time'] = time.strftime('%Y-%m-%d %H:%M:%S')
    alerts.insert(0, data)
    # Emit to dashboard via WebSocket
    socketio.emit('new_alert', data)
    app.logger.info('Received alert: %s', data)
    return jsonify({'status':'ok'})

@app.route('/alerts', methods=['GET'])
def get_alerts():
    return jsonify(alerts[:100])

if __name__ == '__main__':
    # Create logs dir
    os.makedirs('logs', exist_ok=True)
    logging.basicConfig(filename='logs/app.log', level=logging.INFO)
    print('Starting Flask app on http://0.0.0.0:5000')
    socketio.run(app, host='0.0.0.0', port=5000)
