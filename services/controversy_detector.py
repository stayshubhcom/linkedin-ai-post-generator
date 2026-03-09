from services.controversy_rules import rule_score
from services.controversy_llm import ControversyLLM


class ControversyDetector:

    def __init__(self):
        self.llm = ControversyLLM()

    def detect(self, topic):

        r_score = rule_score(topic)

        l_score = self.llm.score_topic(topic)

        final_score = (r_score * 0.4) + (l_score * 0.6)

        return final_score