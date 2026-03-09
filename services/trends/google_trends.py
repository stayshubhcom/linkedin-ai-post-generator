import aiohttp
import xml.etree.ElementTree as ET


async def fetch_google_trends():

    url = "https://trends.google.com/trending/rss?geo=US"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            xml = await response.text()

    root = ET.fromstring(xml)

    trends = []

    for item in root.findall(".//item"):

        title = item.find("title").text
        link = item.find("link").text

        trends.append({
            "source": "google",
            "title": title,
            "url": link
        })

    return trends