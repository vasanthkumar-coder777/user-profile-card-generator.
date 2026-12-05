from flask import Flask, render_template, request, jsonify
from urllib.parse import urlparse

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/api/profile")
def create_profile():
    data = request.get_json(silent=True) or {}

    name = (data.get("name") or "").strip()
    bio = (data.get("bio") or "").strip()
    image_url = (data.get("image_url") or "").strip()

    if not name or not bio:
        return jsonify({"error": "Please enter your name and bio."}), 400

    if image_url:
        parsed = urlparse(image_url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            return jsonify({"error": "Please enter a valid image URL beginning with http:// or https://."}), 400

    profile = {
        "name": name,
        "bio": bio,
        "image_url": image_url
    }
    return jsonify(profile), 200

if __name__ == "__main__":
    app.run(debug=True)
