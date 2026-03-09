from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class TopicSelector:

    def select(self, topics):

        topic_list = "\n".join([f"- {t}" for t in topics])

        prompt = f"""
You are a tech influencer on LinkedIn.

From the following trending engineering topics:

{topic_list}

Choose the 3 strongest topics.

Then merge them into ONE compelling LinkedIn topic.

Return:

final_topic:
post_angle:
reason:
"""

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.6
        )

        return response.choices[0].message.content