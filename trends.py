import feedparser

# Google Trends RSS; feed availability/format may change.
URL = "https://trends.google.com/trending/rss?geo=IN"

def get_trends(limit=15):
    try:
        feed = feedparser.parse(URL)
        items = []
        for entry in feed.entries[:limit]:
            title = getattr(entry, "title", "").strip()
            if title:
                items.append(title)
        return items, None
    except Exception as exc:
        return [], str(exc)
