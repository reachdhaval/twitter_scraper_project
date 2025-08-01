import streamlit as st
from scraper import scrape_tweets
from db import store_scraped_data
from exporter import save_csv, save_json
import pandas as pd

st.title("Twitter Scraper App")

query = st.text_input("Enter keyword or hashtag")
start_date = st.date_input("Start date")
end_date = st.date_input("End date")
limit = st.number_input("Number of tweets", min_value=1, max_value=1000, value=100)

df = pd.DataFrame()

if st.button("Scrape"):
    try:
        df = scrape_tweets(query, start_date, end_date, int(limit))
        if df.empty:
            st.warning("No tweets found for your search. Try a different date or keyword.")
        else:
            st.dataframe(df)
    except Exception as e:
        st.error(f"Failed to scrape tweets: {e}")

if not df.empty:
    if st.button("Upload to MongoDB"):
        try:
            store_scraped_data(query, df)
            st.success("Uploaded to MongoDB!")
        except Exception as e:
            st.error(f"Failed to upload to MongoDB: {e}")

    if st.button("Download as CSV"):
        try:
            save_csv(df, "tweets.csv")
            st.success("CSV Downloaded!")
        except Exception as e:
            st.error(f"Failed to download CSV: {e}")

    if st.button("Download as JSON"):
        try:
            save_json(df, "tweets.json")
            st.success("JSON Downloaded!")
        except Exception as e:
            st.error(f"Failed to download JSON: {e}")
