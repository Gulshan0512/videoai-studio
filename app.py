import os
import fal_client
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    if not os.environ.get("FAL_KEY"):
        return jsonify({"error": "FAL_KEY topilmadi"}), 500

    data = request.get_json()
    prompt = data.get("prompt", "").strip()

    if not prompt:
        return jsonify({"error": "Video tavsifini yozing"}), 400

    try:
        result = fal_client.subscribe(
            "fal-ai/wan/v2.7/text-to-video",
            arguments={
                "prompt": prompt,
                "duration": 5,
                "aspect_ratio": "9:16",
                "resolution": "720p"
            }
        )

        return jsonify({
            "video_url": result["video"]["url"]
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run()
