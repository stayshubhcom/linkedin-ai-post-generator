from openai import OpenAI
from config.settings import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class HookRanker:

    def select_best(self, topic, hooks):

        hook_list = "\n".join([f"{i+1}. {h}" for i, h in enumerate(hooks)])

        prompt = f"""
You are a LinkedIn growth expert.

Topic:
{topic}

Evaluate these hooks:

{hook_list}

Choose the hook most likely to get high engagement on LinkedIn.

Consider:
- curiosity
- clarity
- controversy
- relevance for software engineers

Return:
best_hook_number:
reason:
"""

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        text = response.choices[0].message.content

        return text