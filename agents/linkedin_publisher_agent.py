from agents.base_agent import BaseAgent
from services.linkedin_publisher import LinkedInPublisher


class LinkedInPublisherAgent(BaseAgent):

    def run(self, state):

        print("Publishing to LinkedIn")

        post = state.post_body + "\n\n" + " ".join(state.hashtags)

        publisher = LinkedInPublisher()

        publisher.publish(
            post,
            state.media_files,
            state.media_type
        )

        return state