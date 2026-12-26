from flask import Flask, render_template, request, send_file
from imageinphoto import color_ascii
from video import ascii_video
from werkzeug.utils import secure_filename
import os
import uuid

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024

os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    file = request.files["file"]
    mode = request.form["mode"]

    if not file.filename:
        return "Please select a file", 400

    if mode not in ["bw_image", "color_image", "bw_video", "color_video"]:
        return "Invalid mode", 400

    uid = uuid.uuid4().hex
    path = os.path.join("uploads", uid + "_" + secure_filename(file.filename))
    file.save(path)


    ext = os.path.splitext(file.filename)[1].lower()

    image_formats = [".jpg", ".jpeg", ".png", ".webp"]
    video_formats = [".mp4", ".avi", ".mov", ".mkv"]

    if mode.endswith("image") and ext not in image_formats:
        return "Please upload an image, not a video.", 400

    if mode.endswith("video") and ext not in video_formats:
        return "Please upload a video, not an image.", 400

    color = mode.startswith("color")

    if mode.endswith("image"):
        output = f"outputs/{uid}.png"
        result = color_ascii(path, output, color=color)

    else:
        output = f"outputs/{uid}.mp4"
        result = ascii_video(path, output, color=color)

    if result != output or not os.path.isfile(output):
        return str(result), 400

    return send_file(output, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 5000)),
            debug=False)