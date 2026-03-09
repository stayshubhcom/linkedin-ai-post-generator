from config.topic_vocabulary import TOPIC_KEYWORDS
from services.embedding_service import EmbeddingService
from services.similarity import cosine_similarity


class TopicFilter:

    def __init__(self):

        self.embedder = EmbeddingService()

        self.keyword_embeddings = self.embedder.embed(TOPIC_KEYWORDS)


    def is_relevant(self, title):

        title_embedding = self.embedder.embed([title])[0]

        max_score = 0

        for keyword_embedding in self.keyword_embeddings:

            score = cosine_similarity(title_embedding, keyword_embedding)

            if score > max_score:
                max_score = score

        return max_score > 0.50