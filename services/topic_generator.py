from openai import OpenAI
from config.settings import settings
from config.topic_vocabulary import TOPIC_KEYWORDS
from services.db_service import DBService

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class TopicGenerator:

    def generate_topics(self, count=10):

        prompt = f"""
                Generate {count} trending LinkedIn post topics for software engineers.

                Focus on these domains:
                {", ".join(TOPIC_KEYWORDS)}

                Topics should be:
                - educational
                - controversial or debatable
                - useful for engineers
                - relevant to AI, data engineering, system design or coding interviews

                Return only a numbered list.
                """

        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        text = response.choices[0].message.content

        topics = []

        for line in text.split("\n"):
            line = line.strip()

            if line and line[0].isdigit():
                topic = line.split(".", 1)[1].strip()
                topics.append(topic)

        return topics
    
    def store_generated_topics(self, topics):

        conn = DBService().get_connection()
        cursor = conn.cursor()

        for topic in topics:
            cursor.execute("""
            INSERT INTO trends (
                source,
                title,
                url,
                raw_signal,
                signal_score,
                controversy_score,
                filtered
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (title) DO NOTHING
            """, (
                "llm_generated",
                topic,
                "",
                1.0,
                0.0,
                0.0,
                True
            ))
        conn.commit()