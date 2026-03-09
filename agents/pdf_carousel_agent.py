from agents.base_agent import BaseAgent
from services.pdf_carousel_generator import PDFCarouselGenerator


class PDFCarouselAgent(BaseAgent):

    def run(self, state):

        if state.media_type != "pdf_carousel":
            return state

        print("Generating PDF Carousel")

        generator = PDFCarouselGenerator()

        slides = generator.generate_slides(
            state.topic,
            state.post_body
        )

        print("Slides generated:", slides)

        pdf_file = generator.render_pdf(slides)

        state.media_files.append(pdf_file)

        print("Carousel created:", pdf_file)

        return state