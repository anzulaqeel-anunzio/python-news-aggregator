# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

# Configuration for news sources
# Developed for Anunzio International by Anzul Aqeel

SOURCES = [
    {
        "name": "Tech Crunch Mock",
        "url": "https://techcrunch.com", # Real URL, but code will scrape generic tags
        "selector": "h2.post-block__title"
    },
    {
        "name": "Hacker News (YCombinator)",
        "url": "https://news.ycombinator.com/",
        "selector": ".titleline > a"
    }
]

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
