from orchestrator.state import PipelineState

from agents.trends_agent import TrendAgent
from agents.topic_filter_agent import TopicFilterAgent
from agents.trend_cleanup_agent import TrendCleanupAgent
from agents.topic_deduplication_agent import TopicDeduplicationAgent
from agents.controversy_agent import ControversyAgent
from agents.trend_scoring_agent import TrendScoringAgent
from agents.topic_selector_agent import TopicSelectorAgent
from agents.content_strategy_agent import ContentStrategyAgent
from agents.hook_generator_agent import HookGeneratorAgent
from agents.hook_ranker_agent import HookRankerAgent
from agents.post_generator_agent import PostGeneratorAgent
from agents.media_decision_agent import MediaDecisionAgent
from agents.pdf_carousel_agent import PDFCarouselAgent
from agents.image_generator_agent import ImageGeneratorAgent
from agents.quality_reviewer_agent import QualityReviewerAgent
from agents.linkedin_publisher_agent import LinkedInPublisherAgent

class Pipeline:

    def run(self):

        state = PipelineState()

        state = TrendAgent().run(state)

        state = TopicFilterAgent().run(state)

        state = TopicDeduplicationAgent().run(state)

        state = TrendCleanupAgent().run(state)

        state = ControversyAgent().run(state)

        state = TrendScoringAgent().run(state)

        state = TopicSelectorAgent().run(state)

        state = ContentStrategyAgent().run(state)

        state = HookGeneratorAgent().run(state)

        state = HookRankerAgent().run(state)

        state = PostGeneratorAgent().run(state)

        state = MediaDecisionAgent().run(state)
        
        state = PDFCarouselAgent().run(state)

        state = ImageGeneratorAgent().run(state)

        state = QualityReviewerAgent().run(state)

        state = LinkedInPublisherAgent().run(state)

        return state