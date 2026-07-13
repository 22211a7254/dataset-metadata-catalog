from flask import Flask, jsonify
from routes import dataset_routes
from logger import app_logger, error_logger
import os

app = Flask(__name__)

# Register all API routes
app.register_blueprint(dataset_routes)

app_logger.info("Routes registered successfully.")


# ==========================
# Home Route
# ==========================
@app.route("/")
def home():

    app_logger.info("Home API accessed.")

    return jsonify({
        "message": "Dataset Metadata Catalog API is Running Successfully!"
    })


# ==========================
# 404 Error
# ==========================
@app.errorhandler(404)
def not_found(error):

    error_logger.error(f"404 Error : {error}")

    return jsonify({
        "error": "API endpoint not found."
    }), 404


# ==========================
# 500 Error
# ==========================
@app.errorhandler(500)
def internal_server_error(error):

    error_logger.error(f"500 Error : {error}")

    return jsonify({
        "error": "Internal Server Error."
    }), 500


# Start Flask Server


if __name__ == "__main__":

    app_logger.info("Flask Server Started.")

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )