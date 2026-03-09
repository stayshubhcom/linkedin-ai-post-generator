from agents.base_agent import BaseAgent
from services.trend_cleanup import TrendCleanup


class TrendCleanupAgent(BaseAgent):

    def run(self, state):

        print("Running Trend Cleanup")

        TrendCleanup().remove_irrelevant()

        return state