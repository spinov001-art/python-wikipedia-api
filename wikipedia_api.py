"""
Wikipedia API Client — No Key Required
Search articles, get summaries, random pages, and page content.
"""

import json
import urllib.request
import ssl
import urllib.parse


class WikiClient:
    """Wikipedia REST API client."""
    
    BASE = "https://en.wikipedia.org/api/rest_v1"
    ACTION = "https://en.wikipedia.org/w/api.php"
    
    def __init__(self, lang="en"):
        self._ctx = ssl.create_default_context()
        self.base = f"https://{lang}.wikipedia.org/api/rest_v1"
        self.action = f"https://{lang}.wikipedia.org/w/api.php"
    
    def _get(self, url):
        req = urllib.request.Request(url, headers={"User-Agent": "PythonWikiClient/1.0"})
        return json.loads(urllib.request.urlopen(req, context=self._ctx).read())
    
    def summary(self, title):
        """Get article summary."""
        title = urllib.parse.quote(title.replace(" ", "_"))
        data = self._get(f"{self.base}/page/summary/{title}")
        return {
            "title": data.get("title"),
            "extract": data.get("extract"),
            "description": data.get("description"),
            "thumbnail": data.get("thumbnail", {}).get("source"),
            "url": data.get("content_urls", {}).get("desktop", {}).get("page"),
        }
    
    def search(self, query, limit=10):
        """Search Wikipedia articles."""
        params = urllib.parse.urlencode({
            "action": "query", "list": "search", "srsearch": query,
            "srlimit": limit, "format": "json",
        })
        data = self._get(f"{self.action}?{params}")
        return [{
            "title": r["title"],
            "snippet": r.get("snippet", "").replace('<span class="searchmatch">', '').replace('</span>', ''),
            "size": r.get("size", 0),
            "wordcount": r.get("wordcount", 0),
        } for r in data.get("query", {}).get("search", [])]
    
    def random(self, count=5):
        """Get random articles."""
        params = urllib.parse.urlencode({
            "action": "query", "list": "random", "rnlimit": count,
            "rnnamespace": 0, "format": "json",
        })
        data = self._get(f"{self.action}?{params}")
        return [{"title": r["title"], "id": r["id"]} for r in data.get("query", {}).get("random", [])]
    
    def on_this_day(self, month=None, day=None):
        """Get events that happened on this day."""
        from datetime import date
        today = date.today()
        m = month or today.month
        d = day or today.day
        data = self._get(f"{self.base}/feed/onthisday/events/{m}/{d}")
        return [{
            "year": e.get("year"),
            "text": e.get("text"),
        } for e in data.get("events", [])[:10]]


if __name__ == "__main__":
    wiki = WikiClient()
    
    print("=== Wikipedia Search: 'Python programming' ===\n")
    for r in wiki.search("Python programming", limit=5):
        print(f"  📄 {r['title']} ({r['wordcount']} words)")
    
    print("\n=== Summary: Python ===\n")
    s = wiki.summary("Python (programming language)")
    print(f"  {s['extract'][:200]}...")
    
    print("\n=== On This Day ===\n")
    for e in wiki.on_this_day()[:3]:
        print(f"  {e['year']}: {e['text'][:80]}")
