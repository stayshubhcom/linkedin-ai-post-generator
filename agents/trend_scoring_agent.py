from agents.base_agent import BaseAgent
from services.db_service import DBService
from services.trend_scorer import TrendScorer


class TrendScoringAgent(BaseAgent):

    def run(self, state):

        print("Running Trend Scoring")

        conn = DBService().get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, source, controversy_score, collected_at
            FROM trends
            WHERE filtered = TRUE
        """)

        rows = cursor.fetchall()

        scorer = TrendScorer()

        scored_topics = []

        for row in rows:

            trend_id, source, controversy, collected_at = row

            score = scorer.calculate(source, controversy, collected_at)

            cursor.execute("""
                UPDATE trends
                SET signal_score = %s
                WHERE id = %s
            """, (score, trend_id))

            scored_topics.append(score)

        conn.commit()

        print(f"Scored {len(rows)} topics")

        return state