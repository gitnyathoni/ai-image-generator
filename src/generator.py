import openai, base64, requests
from pathlib import Path
class ImageGenerator:
    def dalle(self, prompt, size="1024x1024"):
        resp = openai.Image.create(prompt=prompt, n=1, size=size, response_format="b64_json")
        data = resp["data"][0]["b64_json"]
        return base64.b64decode(data)
    def stable_diffusion(self, prompt, steps=30):
        resp = requests.post("http://localhost:7860/sdapi/v1/txt2img",
            json={"prompt": prompt, "steps": steps})
        return base64.b64decode(resp.json()["images"][0])
add inpainting support
