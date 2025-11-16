import requests
from bs4 import BeautifulSoup
import csv

url = "https://news.ycombinator.com/"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

rows = soup.find_all("tr", class_="athing")

# Open CSV file
with open("hackernews.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    # Write header
    writer.writerow(["Rank", "Title", "URL", "Votes", "Comments"])

    for row in rows:
        # Rank
        rank_tag = row.find("span", class_="rank")
        rank = int(rank_tag.text.strip(".") if rank_tag else 0)

        # Title & URL
        title_span = row.find("span", class_="titleline")
        if title_span and title_span.a:
            title = title_span.a.text
            link = title_span.a["href"]
        else:
            title = "N/A"
            link = "N/A"

        # Votes & Comments
        subtext_row = row.find_next_sibling("tr")
        subtext = subtext_row.find("td", class_="subtext") if subtext_row else None

        votes = 0
        comments_count = 0
        if subtext:
            vote_tag = subtext.find("span", class_="score")
            votes = int(vote_tag.text.replace(" points", "")) if vote_tag else 0

            comments_tag = subtext.find_all("a")[-1]
            if "comment" in comments_tag.text:
                comments_count = int(comments_tag.text.split()[0])

        # Write row to CSV
        writer.writerow([rank, title, link, votes, comments_count])

        print(f"{rank}. {title} | Votes: {votes} | Comments: {comments_count}")
