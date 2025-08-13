from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Password to reveal after reaching target score
TARGET_SCORE = 20
PASSWORD = "@iM_is_ReQuIred"
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/check_score", methods=["POST"])
def check_score():
    data = request.get_json()
    score = data.get("score", 0)
    if score >= TARGET_SCORE:
        return jsonify({"reveal": True, "password": PASSWORD})
    return jsonify({"reveal": False})

if __name__ == "__main__":
    app.run(debug=True)
