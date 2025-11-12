from flask import Flask, request, jsonify, send_file
from src.generator import ImageGenerator
import io
app = Flask(__name__)
gen = ImageGenerator()
@app.post("/generate")
def generate():
    data = request.json
    img = gen.dalle(data["prompt"], data.get("size","1024x1024"))
    return send_file(io.BytesIO(img), mimetype="image/png")
