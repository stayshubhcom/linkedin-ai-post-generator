from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class HookGenerator:

    def generate(self, topic, strategy):

        prompt = f"""
You are a LinkedIn content expert.

Topic:
{topic}

Strategy:
{strategy}

Generate 3 different LinkedIn hooks.

Hooks must:
- be short
- create curiosity
- encourage people to read further
- be relevant for software engineers

Return only the hooks.
"""

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        text = response.choices[0].message.content

        hooks = [h.strip() for h in text.split("\n") if h.strip()]

        return hooks[:3]