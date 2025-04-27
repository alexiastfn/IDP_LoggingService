from datetime import time

import requests
from flask import Flask, request, jsonify


app = Flask(__name__)
app.config['SECRET_KEY'] = 'InstrumentePentruDezvoltareaProgramelorTM'

LOKI_URL = "http://loki:3100/loki/api/v1/push"

@app.route('/log', methods=['POST'])
def log_event():
    data = request.json
    log_entry = {
        "streams": [{
            "stream": {
                "service": "chat-app",
                "env": "production"
            },
            "values": [
                [str(int(time.time() * 1e9)),
                 f"action={data.get('action')} user={data.get('user_id')} channel={data.get('channel_id')}"]
            ]
        }]
    }
    requests.post(LOKI_URL, json=log_entry)
    return jsonify({"status": "logged"}), 200