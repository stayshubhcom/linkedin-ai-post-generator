from datetime import datetime, timezone

SOURCE_WEIGHTS = {
    "github": 6,
    "hackernews": 8,
    "stackoverflow": 9,
    "reddit": 8,
    "devto": 7,
    "google": 5,
    "linkedin": 10,
    "llm_generated": 7
}


class TrendScorer:

    def recency_score(self, collected_at):

        now = datetime.now(timezone.utc)

        collected_at = collected_at.replace(tzinfo=timezone.utc)

        diff_hours = (now - collected_at).total_seconds() / 3600

        if diff_hours < 6:
            return 10
        elif diff_hours < 24:
            return 8
        elif diff_hours < 48:
            return 6
        else:
            return 4


    def calculate(self, source, controversy, collected_at):

        source_score = SOURCE_WEIGHTS.get(source, 5)

        recency = self.recency_score(collected_at)

        final = (
            source_score * 0.5 +
            controversy * 0.3 +
            recency * 0.2
        )

        return final