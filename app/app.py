from flask import Flask, jsonify
import logging
import os

app = Flask(__name__)

# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Application state
app_status = {
    "healthy": True
}


@app.route("/")
def home():
    return jsonify({
        "message": "AI DevOps Agent - Sample Application",
        "status": "Running"
    })


@app.route("/health")
def health():
    if not app_status["healthy"]:
        logging.error("Application health check failed")
        return jsonify({
            "status": "unhealthy"
        }), 503

    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/status")
def status():
    return jsonify({
        "application": "Sample Flask Application",
        "status": "Running" if app_status["healthy"] else "Unhealthy"
    })


@app.route("/simulate-failure")
def simulate_failure():
    app_status["healthy"] = False
    logging.error("Failure simulation triggered")

    return jsonify({
        "message": "Application failure simulated"
    }), 200


@app.route("/restore")
def restore():
    app_status["healthy"] = True
    logging.info("Application restored")

    return jsonify({
        "message": "Application restored successfully"
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)