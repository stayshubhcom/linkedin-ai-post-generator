from openai import OpenAI
from config.settings import settings
from jinja2 import Environment, FileSystemLoader
from playwright.sync_api import sync_playwright
import os
import time
import json

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class PDFCarouselGenerator:

    def generate_slides(self, topic, post):

        prompt = f"""
Convert this LinkedIn post into carousel slides.

Topic:
{topic}

Post:
{post}

Rules:
- no limits on number of slides, but be concise
- each slide must contain a precise message
- Limit slide text length to prevent overflow in the PDF
- keep text concise
- no markdown
- no slide titles
- slides flow: Hook → Problem → Explanation → Example → Takeaway → Follow/CTA

Return JSON in this format:
{{
 "slides": [
   "slide text",
   "slide text"
 ]
}}
"""

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4
        )

        text = response.choices[0].message.content

        try:
            data = json.loads(text)
            slides = data["slides"]
        except Exception:
            slides = [post[:120]]

        return slides


    def render_pdf(self, slides):

        env = Environment(loader=FileSystemLoader("templates"))
        template = env.get_template("carousel_template.html")

        html_content = template.render(slides=slides)

        timestamp = int(time.time())

        html_path = f"output/html/carousel_{timestamp}.html"
        pdf_path = f"output/carousels/carousel_{timestamp}.pdf"

        with open(html_path, "w") as f:
            f.write(html_content)

        with sync_playwright() as p:

            browser = p.chromium.launch()

            page = browser.new_page()

            page.goto(f"file://{os.path.abspath(html_path)}")

            page.pdf(
                path=pdf_path,
                width="1080px",
                height="1080px",
                print_background=True
            )

            browser.close()

        return pdf_path