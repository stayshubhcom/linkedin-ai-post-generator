import asyncio

from services.trends.github_trends import fetch_github_trends
from services.trends.hackernews_trends import fetch_hackernews_trends
from services.trends.stackoverflow_trends import fetch_stackoverflow_trends
from services.trends.reddit_trends import fetch_reddit_trends
from services.trends.devto_trends import fetch_devto_trends
from services.trends.google_trends import fetch_google_trends
from services.trends.linkedin_trends import fetch_linkedin_trends


class TrendCollector:

    async def collect(self):

        tasks = [
            fetch_github_trends(),
            fetch_hackernews_trends(),
            fetch_stackoverflow_trends(),
            fetch_reddit_trends(),
            fetch_devto_trends(),
            fetch_google_trends(),
            fetch_linkedin_trends()
        ]

        results = await asyncio.gather(*tasks)

        trends = []

        for result in results:
            trends.extend(result)

        return trends