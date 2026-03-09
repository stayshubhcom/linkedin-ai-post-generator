import aiohttp


async def fetch_devto_trends():

    url = "https://dev.to/api/articles?top=1"

    async with aiohttp.ClientSession() as session:

        async with session.get(url) as response:

            data = await response.json()

    posts = []

    for article in data[:50]:

        posts.append({
            "source": "devto",
            "title": article["title"],
            "url": article["url"]
        })

    return posts