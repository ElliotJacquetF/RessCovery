import sys
import json
import requests
from datetime import datetime, timedelta
import time

def validate_input(topic, days):
    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("Topic must be a non-empty string.")
    if not isinstance(days, int) or days <= 0 or days > 30:
        raise ValueError("Days must be an integer between 1 and 30.")

def fetch_hn_posts(topic, days):
    # Use Algolia HN Search API
    base_url = "https://hn.algolia.com/api/v1/search_by_date"
    now = datetime.utcnow()
    start_time = now - timedelta(days=days)
    start_timestamp = int(time.mktime(start_time.timetuple()))
    page = 0
    hits = []
    while True:
        params = {
            'query': topic,
            'tags': 'story',
            'numericFilters': f'created_at_i>={start_timestamp}',
            'page': page,
            'hitsPerPage': 100
        }
        resp = requests.get(base_url, params=params)
        if resp.status_code != 200:
            break
        data = resp.json()
        if not data['hits']:
            break
        hits.extend(data['hits'])
        if page >= data['nbPages'] - 1:
            break
        page += 1
    return hits

def filter_relevant(posts, topic):
    topic_lower = topic.lower()
    relevant = []
    for post in posts:
        title = post.get('title', '') or ''
        if topic_lower in title.lower():
            relevant.append(post)
    return relevant

def format_output(posts):
    output = []
    for post in posts:
        output.append({
            'title': post.get('title'),
            'url': post.get('url'),
            'author': post.get('author'),
            'created_at': post.get('created_at'),
            'points': post.get('points'),
            'objectID': post.get('objectID')
        })
    return output

def main():
    if len(sys.argv) != 3:
        print(json.dumps({"error": "Usage: scrap-hacker-news <topic> <days>"}))
        sys.exit(1)
    topic = sys.argv[1]
    try:
        days = int(sys.argv[2])
    except ValueError:
        print(json.dumps({"error": "Days must be an integer."}))
        sys.exit(1)
    try:
        validate_input(topic, days)
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)
    posts = fetch_hn_posts(topic, days)
    relevant = filter_relevant(posts, topic)
    output = format_output(relevant)
    print(json.dumps({"results": output}, indent=2))

if __name__ == "__main__":
    main()
