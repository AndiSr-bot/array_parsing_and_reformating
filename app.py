from flask import Flask, request, jsonify
from collections import defaultdict

app = Flask(__name__)

@app.route("/parse", methods=["POST"])
def group_data():
    data = request.get_json()

    result = defaultdict(lambda: defaultdict(list))

    for item in data:
        cat = item["category"]
        sub = item["sub_category"]
        result[cat][sub].append({
            "id": item["id"],
            "name": item["name"]
        })

    # ubah nested defaultdict ke dict biasa
    final_result = {k: dict(v) for k, v in result.items()}

    return jsonify(final_result)


if __name__ == "__main__":
    app.run(debug=True)
