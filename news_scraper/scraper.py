# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import requests
from bs4 import BeautifulSoup
from .sources import SOURCES, USER_AGENT

def scrape_headlines(keyword_filter=None):
    headers = {"User-Agent": USER_AGENT}
    aggregated_news = []

    for source in SOURCES:
        print(f"Scraping {source['name']}...")
        try:
            response = requests.get(source['url'], headers=headers, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, "html.parser")
                headlines = soup.select(source['selector'])
                
                for h in headlines:
                    text = h.get_text().strip()
                    link = h.get('href')
                    
                    # Basic relative link handling
                    if link and not link.startswith('http'):
                        # Very simple join, not robust handling for root relative
                        link = source['url'] + link

                    if keyword_filter and keyword_filter.lower() not in text.lower():
                        continue

                    aggregated_news.append({
                        "source": source['name'],
                        "headline": text,
                        "link": link
                    })
            else:
                print(f"Failed to fetch {source['name']}: {response.status_code}")
                
        except Exception as e:
            print(f"Error scraping {source['name']}: {e}")

    return aggregated_news

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
