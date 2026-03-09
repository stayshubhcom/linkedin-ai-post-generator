from services.text_similarity import similarity


class TopicDeduplicator:

    def deduplicate(self, topics):

        unique_topics = []

        for topic in topics:

            is_duplicate = False

            for existing in unique_topics:

                if similarity(topic, existing) > 0.75:
                    is_duplicate = True
                    break

            if not is_duplicate:
                unique_topics.append(topic)

        return unique_topics