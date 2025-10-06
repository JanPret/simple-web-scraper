# simple_web_scraper.py
from urllib.robotparser import RobotFileParser
import requests
from bs4 import BeautifulSoup

def allowed_by_robots(base_url, user_agent="my-bot"):
    rp = RobotFileParser()
    rp.set_url(base_url.rstrip("/") + "/robots.txt")
    rp.read()
    return rp.can_fetch(user_agent, base_url)

def main():
    url = "https://news.ycombinator.com/"

    if not allowed_by_robots(url):
        print("⛔ Not allowed to scrape this site according to robots.txt")
        return
    print("✅ Allowed to scrape, proceeding...")

    response = requests.get(url)
    if response.status_code != 200:
        print("❌ Failed to fetch page:", response.status_code)
        return

    soup = BeautifulSoup(response.text, "html.parser")

    # Try several known selectors
    headlines = soup.select("a.titlelink")
    if not headlines:
        headlines = soup.select("a.storylink")
    if not headlines:
        headlines = soup.select("span.titleline a")  # works on latest HN layout

    if not headlines:
        print("😕 No headlines found — site layout might have changed.")
        print("Try viewing the HTML to find the right tag/class.")
        return

    print("\n📰 Latest Headlines:\n")
    for i, link in enumerate(headlines[:10], start=1):
        print(f"{i}. {link.text.strip()}")
        print("   Link:", link["href"], "\n")

if __name__ == "__main__":
    main()
