from agents.base_agent import BaseAgent
from services.topic_deduplicator import TopicDeduplicator


class TopicDeduplicationAgent(BaseAgent):

    def run(self, state):

        print("Running Topic Deduplication")

        topics = state.trend_candidates

        deduplicator = TopicDeduplicator()

        unique_topics = deduplicator.deduplicate(topics)

        print(f"Topics before deduplication: {len(topics)}")
        print(f"Topics after deduplication: {len(unique_topics)}")

        state.trend_candidates = unique_topics

        return state