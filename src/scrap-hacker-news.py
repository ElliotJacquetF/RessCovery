import sys
import json
import requests
from datetime import datetime, timedelta
import re

def validate_input(topic, days):
    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("Topic must be a non-empty string.")
    if not isinstance(days, int) or days < 1 or days > 30:
        raise ValueError("Days must be an integer between 1 and 30.")
    return topic.strip(), days

def fetch_hn_stories(days):
    # Use Algolia API for Hacker News search
    base_url = "https://hn.algolia.com/api/v1/search_by_date"
    hits = []
    page = 0
    now = datetime.utcnow()
    min_time = now - timedelta(days=days)
    while True:
        params = {
            "tags": "story",
            "hitsPerPage": 100,
            "page": page
        }
        resp = requests.get(base_url, params=params)
        resp.raise_for_status()
        data = resp.json()
        for hit in data['hits']:
            created_at = datetime.strptime(hit['created_at'], "%Y-%m-%dT%H:%M:%S.000Z")
            if created_at < min_time:
                return hits
            hits.append(hit)
        if page >= data['nbPages'] - 1:
            break
        page += 1
    return hits

def is_relevant(story, topic):
    # Simple relevance: topic in title or story text (case-insensitive)
    topic_re = re.compile(re.escape(topic), re.IGNORECASE)
    title = story.get('title') or ''
    text = story.get('story_text') or ''
    return bool(topic_re.search(title) or topic_re.search(text))

def filter_stories(stories, topic):
    return [
        {
            "title": s.get("title"),
            "url": s.get("url"),
            "author": s.get("author"),
            "created_at": s.get("created_at"),
            "points": s.get("points"),
            "objectID": s.get("objectID")
        }
        for s in stories if is_relevant(s, topic)
    ]

def main():
    if len(sys.argv) != 3:
        print("Usage: python scrap-hacker-news.py <topic> <days>", file=sys.stderr)
        sys.exit(1)
    topic = sys.argv[1]
    try:
        days = int(sys.argv[2])
    except ValueError:
        print("Days must be an integer.", file=sys.stderr)
        sys.exit(1)
    try:
        topic, days = validate_input(topic, days)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)
    stories = fetch_hn_stories(days)
    relevant = filter_stories(stories, topic)
    print(json.dumps({
        "topic": topic,
        "days": days,
        "retrieved_at": datetime.utcnow().isoformat() + 'Z',
        "results": relevant
    }, indent=2))

if __name__ == "__main__":
    main()
