import re

from concurrent.futures import ThreadPoolExecutor

from tools import scrape_url


def extract_urls(results):

    urls = []

    for item in results:

        if "url" in item:

            urls.append(item["url"])

    return urls


def scrape_multiple_urls(urls):

    docs = []

    with ThreadPoolExecutor(max_workers=5) as executor:

        pages = executor.map(
            scrape_url.invoke,
            urls
        )

        docs.extend(pages)

    return docs


def combine_documents(documents):

    return "\n\n".join(documents)


def clean_text(text):

    text = re.sub(r"\n+", "\n", text)

    return text.strip()