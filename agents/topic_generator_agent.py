from agents.base_agent import BaseAgent
from services.topic_generator import TopicGenerator


class TopicGeneratorAgent(BaseAgent):

    def run(self, state):

        print("Fallback: generating topics with LLM")

        generator = TopicGenerator()

        topics = generator.generate_topics()

        generator.store_generated_topics(topics)

        state.trend_candidates = topics

        return state