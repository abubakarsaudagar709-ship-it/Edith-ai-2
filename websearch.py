import re

import requests
from html.parser import HTMLParser


class SearchParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.results = []
        self.current_url = None
        self.current_text = []

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return

        attrs = dict(attrs)
        href = attrs.get("href", "")

        if href:
            self.current_url = href
            self.current_text = []

    def handle_data(self, data):
        if self.current_url:
            self.current_text.append(data)

    def handle_endtag(self, tag):
        if tag != "a" or not self.current_url:
            return

        title = " ".join(
            " ".join(self.current_text).split()
        )

        if title:
            self.results.append(
                (title, self.current_url)
            )

        self.current_url = None
        self.current_text = []


class WebSearcher:

    def search(self, query):
        try:
            response = requests.get(
                "https://html.duckduckgo.com/html/",
                params={"q": query},
                headers={
                    "User-Agent": "Mozilla/5.0"
                },
                timeout=12
            )

            response.raise_for_status()

            parser = SearchParser()
            parser.feed(response.text)

            clean = []

            for title, url in parser.results:
                if "duckduckgo.com" in url:
                    continue

                title = re.sub(
                    r"\s+",
                    " ",
                    title
                ).strip()

                if title:
                    clean.append((title, url))

                if len(clean) >= 5:
                    break

            if not clean:
                return (
                    f"I couldn't find results for "
                    f"'{query}'."
                )

            output = f"Search results for: {query}\n\n"

            for index, (title, url) in enumerate(
                clean,
                1
            ):
                output += (
                    f"{index}. {title}\n"
                    f"{url}\n\n"
                )

            return output.strip()

        except requests.RequestException:
            return "I couldn't reach the web right now."

        except Exception:
            return "Something went wrong during the web search."
