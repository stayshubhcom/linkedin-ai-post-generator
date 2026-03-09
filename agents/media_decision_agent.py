from agents.base_agent import BaseAgent
from services.media_decision import MediaDecision


class MediaDecisionAgent(BaseAgent):

    def run(self, state):

        print("Running Media Decision Agent")

        post = state.post_body

        decision_service = MediaDecision()

        media_type = decision_service.decide(post)

        state.media_type = media_type

        print("Selected media:", media_type)

        return state