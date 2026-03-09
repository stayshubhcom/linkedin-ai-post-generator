import aiohttp
from bs4 import BeautifulSoup


async def fetch_stackoverflow_trends():

    url = "https://stackoverflow.com/questions?tab=Hot"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            html = await response.text()

    soup = BeautifulSoup(html, "lxml")

    questions = []

    for q in soup.select(".s-post-summary")[:50]:

        title = q.select_one(".s-link").text.strip()

        link = "https://stackoverflow.com" + q.select_one(".s-link")["href"]

        questions.append({
            "source": "stackoverflow",
            "title": title,
            "url": link
        })

    return questions