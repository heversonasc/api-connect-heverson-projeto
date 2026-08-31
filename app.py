from flask import Flask, jsonify

from routes.users_routes import users_bp

app = Flask(__name__)

app.register_blueprint(users_bp)


@app.route("/")
def home():
    return jsonify({
        "message": "API Connect funcionando!"
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)