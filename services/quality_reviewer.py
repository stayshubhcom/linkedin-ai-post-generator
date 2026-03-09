from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class QualityReviewer:

    def review(self, post):

        prompt = f"""
You are a LinkedIn content quality reviewer.

Analyze this post:

{post}

Check:
- readability
- grammar
- LinkedIn formatting
- engagement potential

If the post is good, return:

approved

If it needs improvement, rewrite the post and return:

revised_post:
"""

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )

        return response.choices[0].message.content