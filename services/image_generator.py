from openai import OpenAI
from config.settings import settings
import base64
import time

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class ImageGenerator:

    def generate(self, topic, post):

        prompt = f"""
Create a clean LinkedIn-style illustration for this topic:

{topic}

Context:
{post}

Style:
minimal
professional
tech illustration
white background
LinkedIn friendly
"""

        result = client.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="1024x1024",
        )

        image_base64 = result.data[0].b64_json

        image_bytes = base64.b64decode(image_base64)

        filename = f"output/images/image_{int(time.time())}.png"

        with open(filename, "wb") as f:
            f.write(image_bytes)

        return filename