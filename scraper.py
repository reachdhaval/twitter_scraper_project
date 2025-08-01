import snscrape.modules.twitter as sntwitter
import pandas as pd

def scrape_tweets(query, start_date, end_date, limit):
    tweets = []
    try:
        for i, tweet in enumerate(
            sntwitter.TwitterSearchScraper(f"{query} since:{start_date} until:{end_date}").get_items()
        ):
            if i >= limit:
                break
            tweets.append({
                'date': tweet.date,
                'id': tweet.id,
                'url': tweet.url,
                'content': tweet.content,
                'user': tweet.user.username,
                'reply_count': tweet.replyCount,
                'retweet_count': tweet.retweetCount,
                'language': tweet.lang,
                'source': tweet.source,
                'like_count': tweet.likeCount
            })
    except Exception as e:
        # If scraping fails, return empty DataFrame
        return pd.DataFrame()
    return pd.DataFrame(tweets)
