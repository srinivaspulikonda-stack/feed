"""GET /jobs?city=Pune&q=analyst  ->  JSON list of fresher jobs, newest first."""
from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


@app.get("/")
def index():
    return jsonify(service="job-feed", try_it="/jobs?city=Pune&q=analyst")


@app.get("/jobs")
def jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_only = request.args.get("fresher_only", "true").strip().lower() not in ("false", "0", "no")
    return jsonify(search(JOBS, city=city, role_contains=q, fresher_only=fresher_only))


if __name__ == "__main__":
    app.run(debug=True)