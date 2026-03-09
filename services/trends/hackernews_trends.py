import aiohttp
import asyncio


async def fetch_hackernews_trends():

    url = "https://hacker-news.firebaseio.com/v0/topstories.json"

    async with aiohttp.ClientSession() as session:

        async with session.get(url) as response:
            ids = await response.json()

        ids = ids[:50]

        tasks = []

        for story_id in ids:
            tasks.append(fetch_story(session, story_id))

        stories = await asyncio.gather(*tasks)

    return stories


async def fetch_story(session, story_id):

    url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"

    async with session.get(url) as response:

        item = await response.json()

        return {
            "source": "hackernews",
            "title": item.get("title"),
            "url": item.get("url", "")
        }