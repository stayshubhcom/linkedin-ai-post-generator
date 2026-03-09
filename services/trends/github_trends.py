import aiohttp
from bs4 import BeautifulSoup


async def fetch_github_trends():

    url = "https://github.com/trending/python?since=weekly&spoken_language_code=en"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            html = await response.text()

    soup = BeautifulSoup(html, "lxml")

    repos = []

    for repo in soup.select("article.Box-row"):

        repo_title = repo.h2.text.strip().replace("\n", "")
        title = repo_title.split("/")[1].strip()
        desc = repo.p.text.strip().replace("\n", "")
        final_title = f"{title}: {desc}"
        link = "https://github.com" + repo.h2.a["href"]

        repos.append({
            "source": "github",
            "title": final_title,
            "url": link
        })

    return repos