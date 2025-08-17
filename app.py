from flask import Flask
import redis

app = Flask(__name__)
# Bug: wrong hostname for redis service
cache = redis.Redis(host='redis-db', port=6379)

@app.route('/')
def hello():
    count = cache.incr('hits')
    return f"Hello! This page has been viewed {count} times."
