from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class ControversyLLM:

    def score_topic(self, topic):

        prompt = f"""
                    Evaluate how controversial this topic is in the software engineering community.

                    Topic: "{topic}"

                    Return only a number from 0 to 10.

                    0 = purely informational  
                    10 = highly controversial and likely to spark debate
                    """

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        text = response.choices[0].message.content.strip()

        try:
            return float(text)
        except:
            return 0