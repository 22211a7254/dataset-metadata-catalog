from flask import Blueprint, request, jsonify

from services import (
    get_all_datasets,
    get_dataset_by_id,
    add_dataset,
    update_dataset,
    delete_dataset,
    search_dataset,
    increment_view_count,
    increment_download_count
)

from logger import api_logger, error_logger

dataset_routes = Blueprint("dataset_routes", __name__)


# ==========================
# GET ALL DATASETS
# ==========================
@dataset_routes.route("/datasets", methods=["GET"])
def datasets():

    api_logger.info("GET /datasets API called")

    try:
        data = get_all_datasets()
        return jsonify(data), 200

    except Exception as e:
        error_logger.error(f"GET /datasets Error : {e}")
        return jsonify({"error": str(e)}), 500


# ==========================
# GET DATASET BY ID
# ==========================
@dataset_routes.route("/datasets/<dataset_id>", methods=["GET"])
def dataset(dataset_id):

    api_logger.info(f"GET Dataset : {dataset_id}")

    try:
        data = get_dataset_by_id(dataset_id)

        if not data:
            return jsonify({"message": "Dataset not found"}), 404

        return jsonify(data), 200

    except Exception as e:
        error_logger.error(f"GET Dataset Error : {e}")
        return jsonify({"error": str(e)}), 500


# ==========================
# ADD DATASET
# ==========================
@dataset_routes.route("/datasets", methods=["POST"])
def add_new_dataset():

    api_logger.info("POST /datasets API called")

    try:

        data = request.get_json()

        # Validation
        if not data:
            return jsonify({"error": "Request body is required"}), 400

        if "Dataset ID" not in data:
            return jsonify({"error": "Dataset ID is required"}), 400

        if "Dataset Title" not in data:
            return jsonify({"error": "Dataset Title is required"}), 400

        result = add_dataset(data)

        return jsonify(result), 201

    except Exception as e:
        error_logger.error(f"POST Error : {e}")
        return jsonify({"error": str(e)}), 500


# ==========================
# UPDATE DATASET
# ==========================
@dataset_routes.route("/datasets/<dataset_id>", methods=["PUT"])
def update_existing_dataset(dataset_id):

    api_logger.info(f"PUT Dataset : {dataset_id}")

    try:

        data = request.get_json()

        if not data:
            return jsonify({"error": "Request body is required"}), 400

        result = update_dataset(dataset_id, data)

        return jsonify(result), 200

    except Exception as e:
        error_logger.error(f"PUT Error : {e}")
        return jsonify({"error": str(e)}), 500


# ==========================
# DELETE DATASET
# ==========================
@dataset_routes.route("/datasets/<dataset_id>", methods=["DELETE"])
def delete_existing_dataset(dataset_id):

    api_logger.info(f"DELETE Dataset : {dataset_id}")

    try:

        result = delete_dataset(dataset_id)

        return jsonify(result), 200

    except Exception as e:
        error_logger.error(f"DELETE Error : {e}")
        return jsonify({"error": str(e)}), 500


# ==========================
# SEARCH DATASET
# ==========================
@dataset_routes.route("/search", methods=["GET"])
def search():

    api_logger.info("SEARCH API called")

    try:

        keyword = request.args.get("keyword")

        # Validation
        if not keyword:
            return jsonify({"error": "Keyword is required"}), 400

        data = search_dataset(keyword)

        return jsonify(data), 200

    except Exception as e:
        error_logger.error(f"SEARCH Error : {e}")
        return jsonify({"error": str(e)}), 500
    
# ==========================
# UPDATE VIEW COUNT
# ==========================
@dataset_routes.route(
    "/datasets/<dataset_id>/view",
    methods=["PUT"]
)
def update_view_count(dataset_id):

    api_logger.info(
        f"UPDATE VIEW COUNT : {dataset_id}"
    )

    try:

        result = increment_view_count(dataset_id)

        return jsonify(result), 200

    except Exception as e:

        error_logger.error(
            f"VIEW COUNT Error : {e}"
        )

        return jsonify(
            {"error": str(e)}
        ), 500


# ==========================
# UPDATE DOWNLOAD COUNT
# ==========================
@dataset_routes.route(
    "/datasets/<dataset_id>/download",
    methods=["PUT"]
)
def update_download_count(dataset_id):

    api_logger.info(
        f"UPDATE DOWNLOAD COUNT : {dataset_id}"
    )

    try:

        result = increment_download_count(dataset_id)

        return jsonify(result), 200

    except Exception as e:

        error_logger.error(
            f"DOWNLOAD COUNT Error : {e}"
        )

        return jsonify(
            {"error": str(e)}
        ), 500