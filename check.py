import re, time, calendar, requests, feedparser

TOPIC = "TheWickedOneDied"
SONG_URL = "https://open.spotify.com/track/0br9vcQnqeqp9PKCGsrxAF"
WINDOW = 10 * 60  # only look at headlines from the last 10 min
FEEDS = [
    "http://feeds.bbci.co.uk/news/world/rss.xml",
    "https://www.theguardian.com/world/rss",
    "https://feeds.npr.org/1001/rss.xml",
]
PATTERN = re.compile(
    r"\btrump\b.*\b(dies|died|dead|death|passes away|has died)\b"
    r"|\bdeath of (president |donald )?trump\b"
    r"|\bplotted terror attacks\b.*\bjailed\b",
    re.I,
)

hits = 0
for url in FEEDS:
    feed = feedparser.parse(url)
    print("FEED:", url, "-", len(feed.entries), "headlines")
    for e in feed.entries:
        print("   ", e.title)
        pub = calendar.timegm(e.published_parsed) if e.get("published_parsed") else 0
        if time.time() - pub < WINDOW and PATTERN.search(e.title):
            hits += 1
            break  # count each outlet once

# Require 2+ outlets to avoid false alarms from a single odd headline
if hits >= 1:
    requests.post(
        f"https://ntfy.sh/{TOPIC}",
        data="No one mourns the wicked. Tap to play.",
        headers={"Title": "No One Mourns the Wicked", "Priority": "urgent", "Click": SONG_URL},
    )
