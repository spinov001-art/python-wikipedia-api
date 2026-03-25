# Python Wikipedia API Client

Search articles, get summaries, random pages, and "on this day" events. No API key. Zero dependencies.

```bash
python wikipedia_api.py
```

```python
from wikipedia_api import WikiClient

wiki = WikiClient()  # English by default
# wiki = WikiClient(lang="de")  # German Wikipedia

summary = wiki.summary("Python (programming language)")
results = wiki.search("machine learning", limit=10)
random_pages = wiki.random(count=5)
events = wiki.on_this_day(month=3, day=25)
```

## Related

- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis)
- [Wikipedia Scraper on Apify](https://apify.com/knotless_cadence/wikipedia-scraper)

MIT
