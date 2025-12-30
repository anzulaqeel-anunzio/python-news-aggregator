# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import json
import time
from news_scraper.scraper import scrape_headlines

def main():
    print("Starting News Headline Aggregator...")
    
    # Optional: Filter for specific keywords
    # headlines = scrape_headlines(keyword_filter="AI")
    headlines = scrape_headlines() # Get all
    
    if not headlines:
        print("No headlines found.")
        return

    filename = f"headlines_{int(time.time())}.json"
    
    with open(filename, "w", encoding='utf-8') as f:
        json.dump(headlines, f, indent=4, ensure_ascii=False)
        
    print(f"Saved {len(headlines)} headlines to {filename}")

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
