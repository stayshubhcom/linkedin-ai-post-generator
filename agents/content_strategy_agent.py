from agents.base_agent import BaseAgent
from services.content_strategy import ContentStrategy


class ContentStrategyAgent(BaseAgent):

    def run(self, state):

        print("Running Content Strategy Agent")

        topic = state.topic

        strategy_service = ContentStrategy()

        strategy = strategy_service.generate(topic)

        state.strategy = strategy
        print(strategy)
        print("Content Strategy Generated")
        

        return state