import asyncio

from agents.base_agent import BaseAgent
from services.trend_collector import TrendCollector
from services.db_service import DBService


class TrendAgent(BaseAgent):

    def run(self, state):

        print("Running Trend Collector")

        collector = TrendCollector()

        trends = asyncio.run(collector.collect())

        conn = DBService().get_connection()
        cursor = conn.cursor()

        for trend in trends:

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
              VALUES (%s, %s, %s, %s, %s, %s, %s)
              ON CONFLICT (title) DO NOTHING             
              """, (
                  trend["source"],
                  trend["title"],
                  trend["url"],
                  1.0,   # raw signal placeholder
                  0.0,   # signal score (computed later)
                  0.0,   # controversy score (computed later)
                  False
              ))

        conn.commit()

        state.trend_candidates = [t["title"] for t in trends]
        # print(state.trend_candidates)
        print(f"Collected {len(trends)} trends")

        return state