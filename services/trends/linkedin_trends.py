import aiohttp
from bs4 import BeautifulSoup


async def fetch_linkedin_trends():

    url = "https://www.linkedin.com/top-content/technology/"

    async with aiohttp.ClientSession() as session:

        async with session.get(url) as response:

            html = await response.text()

    soup = BeautifulSoup(html, "lxml")

    posts = []

    for post in soup.select(".topic")[:50]:
        title = post.a.text.strip()
        posts.append({
            "source": "linkedin",
            "title": title,
            "url": ""
        })

    return posts