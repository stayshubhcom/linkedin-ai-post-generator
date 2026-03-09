from agents.base_agent import BaseAgent
from services.quality_reviewer import QualityReviewer


class QualityReviewerAgent(BaseAgent):

    def run(self, state):

        print("Running Quality Reviewer")

        reviewer = QualityReviewer()

        result = reviewer.review(state.post_body)

        if "approved" in result.lower():

            print("Post approved")

            return state

        if "revised_post:" in result:

            revised = result.split("revised_post:")[1].strip()

            state.post_body = revised

            print("Post revised by reviewer")

        return state