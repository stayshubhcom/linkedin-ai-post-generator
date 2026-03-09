from agents.base_agent import BaseAgent
from services.controversy_detector import ControversyDetector
from services.db_service import DBService


class ControversyAgent(BaseAgent):

    def run(self, state):

        print("Running Controversy Detector")

        detector = ControversyDetector()

        conn = DBService().get_connection()
        cursor = conn.cursor()

        topics = state.trend_candidates

        scored_topics = []

        for topic in topics:

            score = detector.detect(topic)

            cursor.execute("""
                UPDATE trends
                SET controversy_score = %s
                WHERE title = %s
            """, (score, topic))

            scored_topics.append((topic, score))

        conn.commit()

        state.trend_candidates = scored_topics

        return state