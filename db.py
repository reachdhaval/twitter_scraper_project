from pymongo import MongoClient
from datetime import datetime

def store_scraped_data(scraped_word, df, mongo_uri="mongodb://localhost:27017/", db_name="twitter_db"):
    client = MongoClient(mongo_uri)
    db = client[db_name]
    collection = db['scraped_tweets']
    doc = {
        "Scraped Word": scraped_word,
        "Scraped Date": datetime.now().strftime("%d-%m-%Y"),
        "Scraped Data": df.to_dict(orient='records')
    }
    collection.insert_one(doc)
