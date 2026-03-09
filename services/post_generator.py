from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class PostGenerator:

    def generate(self, topic, strategy, hook):

        prompt = f"""
You are a LinkedIn content creator writing for software engineers.

Topic:
{topic}

Strategy:
{strategy}

Hook:
{hook}

Write a LinkedIn post within linkedin post limit strictly which is 3000 characters.

Guidelines:
- keep paragraphs short
- use whitespace
- include bullet points if useful
- keep tone educational and slightly opinionated
- end with a strong takeaway

Also generate relevant hashtags.

Return format:

post:
hashtags:
"""

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        return response.choices[0].message.content