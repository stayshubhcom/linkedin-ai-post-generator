from agents.base_agent import BaseAgent
from services.topic_selector import TopicSelector
from services.db_service import DBService


class TopicSelectorAgent(BaseAgent):

    def run(self, state):

        print("Running Topic Selector")

        conn = DBService().get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        SELECT title
        FROM trends
        WHERE filtered = TRUE
        ORDER BY signal_score DESC
        LIMIT 10
        """)

        rows = cursor.fetchall()

        topics = [r[0] for r in rows]

        selector = TopicSelector()

        result = selector.select(topics)

        state.topic = result

        print("Selected Topic Narrative:")
        print(result)

        return state