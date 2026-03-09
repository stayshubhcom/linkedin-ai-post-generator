from agents.base_agent import BaseAgent
from services.db_service import DBService
from services.topic_filter import TopicFilter
from agents.topic_generator_agent import TopicGeneratorAgent


class TopicFilterAgent(BaseAgent):

    def run(self, state):

        print("Running Topic Vocabulary Filter")

        conn = DBService().get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, title FROM trends WHERE filtered = FALSE"
        )

        rows = cursor.fetchall()

        filter_service = TopicFilter()

        valid_topics = []

        for row in rows:

            trend_id, title = row

            if filter_service.is_relevant(title):

                cursor.execute(
                    "UPDATE trends SET filtered = TRUE WHERE id = %s",
                    (trend_id,)
                )

                valid_topics.append(title)

        conn.commit()

        state.trend_candidates = valid_topics

        

        if len(valid_topics) == 0:
            print("No relevant trends found after filtering")
            return TopicGeneratorAgent().run(state)
        
        print(f"Relevant topics found: {len(valid_topics)}")
        return state