from agents.base_agent import BaseAgent
from services.post_generator import PostGenerator


class PostGeneratorAgent(BaseAgent):

    def run(self, state):

        print("Running Post Generator")

        topic = state.topic
        strategy = state.strategy
        hook = state.best_hook

        generator = PostGenerator()

        result = generator.generate(topic, strategy, hook)

        post = ""
        hashtags = []

        if "post:" in result:
            post = result.split("post:")[1].split("hashtags:")[0].strip()

        if "hashtags:" in result:
            tags = result.split("hashtags:")[1]
            hashtags = [t.strip() for t in tags.split()]

        state.post_body = post
        state.hashtags = hashtags

        print("Post Body:", state.post_body)
        print("Hashtags:", state.hashtags)
        print("Post Generated")

        return state