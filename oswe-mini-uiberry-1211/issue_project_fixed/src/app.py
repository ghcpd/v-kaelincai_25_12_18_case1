"""
Flask Application - User Registration API (fixed copy)
"""
from flask import Flask, request, jsonify, render_template
from src.validators import validate_registration_data

app = Flask(__name__)


@app.route("/")
def index():
    """Render registration page"""
    return render_template("register.html")


@app.route("/api/register", methods=["POST"])
def register():
    """
    User registration API endpoint
    """
# Use silent=True to avoid raising a BadRequest on malformed JSON so we can
    # return a consistent JSON error payload instead of Flask's HTML error page.
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "success": False,
            "message": "Invalid request data"
        }), 400

    username = data.get("username", "")
    email = data.get("email", "")
    birth_date = data.get("birth_date", "")

    # Validate data
    validation_result = validate_registration_data(username, email, birth_date)

    if not validation_result["valid"]:
        return jsonify({
            "success": False,
            "message": "Registration data validation failed",
            "errors": validation_result["errors"]
        }), 400

    # Simulate successful registration
    return jsonify({
        "success": True,
        "message": "Registration successful!",
        "user_id": 12345
    }), 201


@app.route("/api/health", methods=["GET"])
def health():
    """Health check endpoint"""
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
