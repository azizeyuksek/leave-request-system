from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

requests_list = [] # verilerin listesi

@app.route("/izin-talep", methods=["POST"])# POST ile izin talebi oluşturma
def create_request():
    data = request.json

    new_request = {
        "id": len(requests_list) + 1,
        "name": data.get("name"),
        "type": data.get("type"),
        "start_date": data.get("start_date"),
        "end_date": data.get("end_date"),
        "description": data.get("description"),
        "status": "Bekliyor"
    }

    requests_list.append(new_request)
    return jsonify(new_request)


@app.route("/izinler", methods=["GET"])
def get_requests():
    return jsonify(requests_list)


@app.route("/izin-durum/<int:id>", methods=["PUT"])
def update_status(id):
    data = request.json

    for req in requests_list:
        if req["id"] == id:
            req["status"] = data.get("status")
            return jsonify(req)

    return jsonify({"message": "Bulunamadı"}), 404


if __name__ == "__main__":
    app.run(debug=True)