from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class ContentStrategy:

    def generate(self, topic):

        prompt = f"""
You are a LinkedIn content strategist for software engineers.

Topic:
{topic}

Create a content strategy for a LinkedIn post.

The structure should be dynamic depending on the topic.

Return:

audience:
core_idea:
content_style:
key_points:
possible_structure:
"""

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.6
        )

        return response.choices[0].message.content