import os
import requests
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

def get_news(limit):
    response = requests.get(
        "https://content.guardianapis.com/search",
        params={
            "section": "technology",
            "order-by": "newest",
            # How many stories to get
            # Modify the number of items displayed per page 
            "page-size": limit,
            "show-fields": "bodyText",
            "api-key": os.environ["GUARDIAN_API_KEY"],
        },
        timeout=10,
    )
    stories = response.json()["response"]["results"]

    text = ""
    for story in stories:
        text += "Title: " + story["webTitle"] + "\n"
        # Guardian published date is UTC, 11hrs behind Sydney
        published = datetime.fromisoformat(story["webPublicationDate"]).astimezone()
        text += "Published: " + published.strftime("%d %B %Y, %I:%M %p") + "\n"
        text += "Link: " + story["webUrl"] + "\n"
        text += "Article: " + story["fields"]["bodyText"][:3000] + "\n\n"

    return text

if __name__ == "__main__":
    print(get_news(3))


# What text will look like for each story being added 
# Title: Australian writer who won...
# Link: https://www.theguardian.com/...
# Article: The first 3,000 characters...