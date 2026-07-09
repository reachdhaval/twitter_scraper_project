import snscrape.modules.twitter as sntwitter
import pandas as pd

def scrape_tweets(query, start_date, end_date, limit):
    tweets = []
    search = f"{query} since:{start_date} until:{end_date}"
    for i, tweet in enumerate(sntwitter.TwitterSearchScraper(search).get_items()):
        if i >= limit:
            break
        tweets.append({
            'date': tweet.date,
            'id': tweet.id,
            'url': tweet.url,
            'content': getattr(tweet, "rawContent", None) or getattr(tweet, "content", ""),
            'user': getattr(tweet.user, "username", ""),
            'reply_count': tweet.replyCount,
            'retweet_count': tweet.retweetCount,
            'language': tweet.lang,
            'source': tweet.source,
            'like_count': tweet.likeCount
        })
    return pd.DataFrame(tweets)
