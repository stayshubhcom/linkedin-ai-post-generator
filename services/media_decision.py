from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class MediaDecision:

    def decide(self, post):

        prompt = f"""
You are a LinkedIn growth strategist.

Analyze the following post:

{post}

Decide the best media format.

Options:
text_only
single_image
pdf_carousel

Rules:
- opinion posts → text_only
- concept explanations → single_image
- multi-step educational content → pdf_carousel

Return only the media type.
"""

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        return response.choices[0].message.content.strip()