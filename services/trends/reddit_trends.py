import aiohttp
from bs4 import BeautifulSoup


SUBREDDITS = [
    "programming",
    "MachineLearning",
    "dataengineering",
    "learnprogramming",
    "Python",
    "ArtificialIntelligence",
    "technology",
    "DSA"
]


async def fetch_reddit_trends():

    posts = []

    async with aiohttp.ClientSession() as session:

        for sub in SUBREDDITS:

            url = f"https://www.reddit.com/r/{sub}/hot/"

            # headers = {"User-Agent": "Mozilla/5.0"}

            async with session.get(url) as response:
                html = await response.text()

            soup = BeautifulSoup(html, "lxml")

            # Select the anchor tags that hold the post title and link
            for a in soup.select("a[slot='title']")[:50]:
                title = a.get_text(strip=True)
                href = a.get('href', '')

                if not href:
                    url_out = f"https://reddit.com/r/{sub}"
                elif href.startswith('/'):
                    url_out = f"https://reddit.com{href}"
                elif href.startswith('http'):
                    url_out = href
                else:
                    url_out = f"https://reddit.com/{href}"

                posts.append({
                    "source": "reddit",
                    "title": title,
                    "url": url_out
                })

    return posts