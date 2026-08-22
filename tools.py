import requests
import xml.etree.ElementTree as ET


def search_news(topic):

    url = "https://news.google.com/rss/search"

    params = {
        "q": topic,
        "hl": "en-IN",
        "gl": "IN",
        "ceid": "IN:en"
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return []

    root = ET.fromstring(response.text)

    results = []

    for item in root.findall(".//item")[:5]:

        title = item.find("title")

        if title is not None:
            results.append(title.text)

    return results


def search_research(topic):

    url = "http://export.arxiv.org/api/query"

    params = {
        "search_query": f"all:{topic}",
        "start": 0,
        "max_results": 5
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return []

    root = ET.fromstring(response.text)

    results = []

    namespace = {
        "atom": "http://www.w3.org/2005/Atom"
    }

    for entry in root.findall(
        "atom:entry",
        namespace
    ):

        title = entry.find(
            "atom:title",
            namespace
        )

        if title is not None:
            results.append(title.text.strip())

    return results