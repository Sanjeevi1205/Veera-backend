from PIL import Image
import io

async def optimize_image(file, pipeline):
    try:
        image = Image.open(file.file)

        # ✅ Convert to RGB (important for JPEG)
        if image.mode != "RGB":
            image = image.convert("RGB")

        # ✅ Use DB pipeline values (dynamic)
        width = pipeline.width
        height = pipeline.height
        quality = pipeline.quality

        # Resize
        image = image.resize((width, height))

        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=quality)
        buffer.seek(0)

        return buffer

    except Exception as e:
        return {"error": str(e)}
