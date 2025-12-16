from PIL import Image
import io
class Upscaler:
    def upscale(self, img_bytes, factor=2):
        img = Image.open(io.BytesIO(img_bytes))
        w, h = img.size
        return img.resize((w*factor, h*factor), Image.LANCZOS)
