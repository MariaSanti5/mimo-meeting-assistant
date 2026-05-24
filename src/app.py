"""Flask app for Meeting Assistant."""
import asyncio
from flask import Flask, request, jsonify, render_template
from core.engine import MeetingAssistantEngine
from utils.helpers import validate_meeting_data, export_to_markdown

app = Flask(__name__, template_folder="templates")
engine = MeetingAssistantEngine()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    is_valid, error = validate_meeting_data(data)
    if not is_valid:
        return jsonify({"error": error}), 400
    loop = asyncio.new_event_loop()
    try:
        result = loop.run_until_complete(engine.process(data))
        if request.args.get("format") == "markdown":
            return export_to_markdown(result), 200, {"Content-Type": "text/markdown"}
        return jsonify(result)
    finally:
        loop.close()

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "mimo-meeting-assistant"})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
