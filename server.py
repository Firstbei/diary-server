from flask import Flask, request, jsonify

app = Flask(__name__)

# Example: test route
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Server is running on Render!"})

# Example: login route
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    # Replace with your actual login check logic
    if username == "admin" and password == "1234":
        return jsonify({"status": "success", "message": "Login successful!"})
    else:
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

# Example: post diary
@app.route("/post_diary", methods=["POST"])
def post_diary():
    data = request.json
    username = data.get("username")
    content = data.get("content")

    # Save logic here (to database or file)
    # For now just return response
    return jsonify({"status": "success", "message": "Diary posted!", "data": data})

# Example: get diary
@app.route("/get_diary", methods=["GET"])
def get_diary():
    # Example dummy data
    diaries = [
        {"username": "daniel", "content": "Hello from Render!"},
        {"username": "maby", "content": "Hi love ❤️"}
    ]
    return jsonify({"status": "success", "diaries": diaries})


if __name__ == "__main__":
    # Use port 10000 for Render or default 5000 locally
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
