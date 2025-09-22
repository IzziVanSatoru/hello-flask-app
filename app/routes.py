from flask import Blueprint, request, jsonify

main = Blueprint("main", __name__)

# Simulasi "database" sederhana
data_store = []


# ---------------- GET ----------------
@main.route("/", methods=["GET"])
def hello_get():
    return jsonify({"all_data": data_store}), 200


# ---------------- POST ----------------
@main.route("/", methods=["POST"])
def hello_post():
    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json"}), 400

    data = request.get_json()
    data_store.append(data)
    return jsonify({"added": data}), 201


# ---------------- DELETE ----------------
@main.route("/", methods=["DELETE"])
def hello_delete():
    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json"}), 400

    data = request.get_json()
    username = data.get("username")

    if not username:
        return jsonify({"error": "Missing 'username' in request body"}), 400

    # cari item dengan username
    for item in data_store:
        if item.get("username") == username:
            data_store.remove(item)
            return jsonify({"deleted": item}), 200

    return jsonify({"error": f"User '{username}' not found"}), 404
