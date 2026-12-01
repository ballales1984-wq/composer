import os

from flask import Flask, render_template, jsonify, send_from_directory
from flask_cors import CORS
import music_engine
from music_engine.core import scales, chords, harmony
from music_engine.models import Scale, Chord, Progression

# Import Swagger config
from music_engine.api.swagger_config import init_swagger

app = Flask(__name__, template_folder="templates", static_folder="static")
CORS(app)

# Initialize Swagger
init_swagger(app)

# Configure folders
app.config["MUSIC_ENGINE_DIR"] = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)
app.config["PRESETS_DIR"] = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "presets"
)

# Import blueprints
from web_app.api.scales import bp as scales_bp
from web_app.api.chords import bp as chords_bp
from web_app.api.progressions import bp as progressions_bp
from web_app.api.analysis import bp as analysis_bp
from web_app.api.analyzer import bp as analyzer_bp
from web_app.api.circle import bp as circle_bp
from web_app.api.midi import bp as midi_bp
from web_app.api.orchestrator import bp as orchestrator_bp
from web_app.api.ear_training import bp as ear_training_bp

# Register blueprints
app.register_blueprint(scales_bp, url_prefix="/api/scales")
app.register_blueprint(chords_bp, url_prefix="/api/chords")
app.register_blueprint(progressions_bp, url_prefix="/api/progressions")
app.register_blueprint(analysis_bp, url_prefix="/api/analysis")
app.register_blueprint(analyzer_bp, url_prefix="/api/analyzer")
app.register_blueprint(circle_bp, url_prefix="/api/circle")
app.register_blueprint(midi_bp, url_prefix="/api/midi")
app.register_blueprint(orchestrator_bp, url_prefix="/api/orchestrator")
app.register_blueprint(ear_training_bp, url_prefix="/api/ear-training")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/fretboard")
def fretboard():
    return render_template("fretboard.html")


@app.route("/scales")
def scales_page():
    return render_template("scales.html")


@app.route("/chords")
def chords_page():
    return render_template("chords.html")


@app.route("/progressions")
def progressions_page():
    return render_template("progressions.html")


@app.route("/analyzer")
def analyzer():
    return render_template("analyzer.html")


@app.route("/learn")
def learn():
    return render_template("learn.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/realtime")
def realtime():
    return render_template("realtime.html")


@app.route("/controller")
def controller():
    return render_template("controller.html")


@app.route("/controller2")
def controller2():
    return render_template("controller2.html")


@app.route("/ear-training")
def ear_training():
    return render_template("ear_training.html")


@app.route("/static/<path:filename>")
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.errorhandler(404)
def not_found(e):
    return render_template("error.html", error=404, message="Page not found"), 404


@app.errorhandler(500)
def server_error(e):
    return render_template(
        "error.html", error=500, message="Internal server error"
    ), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
