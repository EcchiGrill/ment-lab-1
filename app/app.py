import os
import socket
import redis
from flask import Flask, jsonify

DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = int(os.getenv("DB_PORT", "6379"))

app = Flask(__name__)
db = redis.Redis(host=DB_HOST, port=DB_PORT, socket_connect_timeout=2,
                 socket_timeout=2, decode_responses=True)


def container_ip() -> str:
    """IP-адреса контейнера (перший інтерфейс, через який іде маршрут до БД)."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect((DB_HOST, DB_PORT))
            return s.getsockname()[0]
    except OSError:
        return socket.gethostbyname(socket.gethostname())


@app.get("/")
def index():
    try:
        hits = db.incr("hits")
    except redis.RedisError as exc:
        return jsonify(service="app", hostname=socket.gethostname(),
                       error=f"db unavailable: {exc}"), 503
    return jsonify(
        service="app",
        hostname=socket.gethostname(),
        ip=container_ip(),
        db=f"{DB_HOST}:{DB_PORT}",
        hits=hits,
    )


@app.get("/health")
def health():
    """Ендпоінт для healthcheck: здоровий лише тоді, коли БД відповідає на PING."""
    try:
        db.ping()
        return jsonify(status="ok", db="up"), 200
    except redis.RedisError as exc:
        return jsonify(status="fail", db=str(exc)), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
