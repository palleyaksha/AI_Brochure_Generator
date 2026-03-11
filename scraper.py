from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin, urlparse


# Standard headers to fetch a website
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

_DEFAULT_TIMEOUT_SECONDS = 20


def fetch_website_contents(url):
    """
    Return the title and contents of the website at the given url;
    truncate to 2,000 characters as a sensible limit
    """
    try:
        response = requests.get(url, headers=headers,
                                timeout=_DEFAULT_TIMEOUT_SECONDS)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return (f"Error fetching {url}\n\n{e}")[:2_000]

    soup = BeautifulSoup(response.content, "html.parser")
    title = soup.title.string if soup.title else "No title found"
    if soup.body:
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()
        text = soup.body.get_text(separator="\n", strip=True)
    else:
        text = ""
    return (title + "\n\n" + text)[:2_000]


def fetch_website_links(url):
    """
    Return the links on the webiste at the given url
    I realize this is inefficient as we're parsing twice! This is to keep the code in the lab simple.
    Feel free to use a class and optimize it!
    """
    try:
        response = requests.get(url, headers=headers,
                                timeout=_DEFAULT_TIMEOUT_SECONDS)
        response.raise_for_status()
    except requests.exceptions.RequestException:
        return []

    soup = BeautifulSoup(response.content, "html.parser")
    links = [link.get("href") for link in soup.find_all("a")]
    return [link for link in links if link]


def crawl_website(base_url, max_pages=8):

    visited = set()
    pages_content = []

    links = fetch_website_links(base_url)

    for link in links:

        full_url = urljoin(base_url, link)

        # Only crawl internal links
        if urlparse(full_url).netloc != urlparse(base_url).netloc:
            continue

        if full_url in visited:
            continue

        try:
            content = fetch_website_contents(full_url)

            pages_content.append(
                f"\n\n### Page: {full_url}\n{content}"
            )

            visited.add(full_url)

            if len(pages_content) >= max_pages:
                break

        except:
            continue

    return "\n".join(pages_content)
