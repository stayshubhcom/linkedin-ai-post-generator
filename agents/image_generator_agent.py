from agents.base_agent import BaseAgent
from services.image_generator import ImageGenerator


class ImageGeneratorAgent(BaseAgent):

    def run(self, state):

        if state.media_type != "single_image":
            return state

        print("Generating image")

        generator = ImageGenerator()

        image_path = generator.generate(
            state.topic,
            state.post_body
        )

        state.media_files.append(image_path)

        print("Image created:", image_path)

        return state