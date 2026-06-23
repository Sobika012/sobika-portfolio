from flask import Flask, jsonify
from flask_cors import CORS
import redis

app = Flask(__name__)
CORS(app)

r = redis.Redis(host='redis', port=6379)

@app.route('/api/visit')
def visit():
    count = r.incr('visitor_count')
    return jsonify({'visitors': int(count)})

@app.route('/api/count')
def count():
    count = r.get('visitor_count') or 0
    return jsonify({'visitors': int(count)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)