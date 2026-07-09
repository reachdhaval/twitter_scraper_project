import streamlit as st
from scraper import scrape_tweets
from db import store_scraped_data
import pandas as pd

st.title("Twitter Scraper App")

TEXT_COLUMNS = ("content", "text", "tweet_text", "full_text", "body")


def normalize_tweet_csv(uploaded_df):
    df = uploaded_df.copy()
    text_column = next((column for column in TEXT_COLUMNS if column in df.columns), None)
    if text_column is None:
        expected = ", ".join(TEXT_COLUMNS)
        raise ValueError(f"CSV must include one text column: {expected}.")
    if text_column != "content":
        df = df.rename(columns={text_column: "content"})
    return df.dropna(subset=["content"])


if "tweets_df" not in st.session_state:
    st.session_state["tweets_df"] = pd.DataFrame()
if "scraped_word" not in st.session_state:
    st.session_state["scraped_word"] = ""

query = st.text_input("Enter keyword or hashtag")
start_date = st.date_input("Start date")
end_date = st.date_input("End date")
limit = st.number_input("Number of tweets", min_value=1, max_value=1000, value=100)
uploaded_csv = st.file_uploader(
    "Or import an Xquik CSV export",
    type=["csv"],
    help="Use a CSV with content, text, tweet_text, full_text, or body.",
)

if uploaded_csv is not None:
    try:
        st.session_state["tweets_df"] = normalize_tweet_csv(pd.read_csv(uploaded_csv))
        st.session_state["scraped_word"] = "xquik_csv_import"
        st.success(f"Loaded {len(st.session_state['tweets_df'])} rows from the CSV.")
    except Exception as e:
        st.error(f"Failed to import CSV: {e}")

if st.button("Scrape"):
    try:
        df = scrape_tweets(query, start_date, end_date, int(limit))
        if df.empty:
            st.warning("No tweets found for your search. Try a different date or keyword.")
        else:
            st.session_state["tweets_df"] = df
            st.session_state["scraped_word"] = query
    except Exception as e:
        st.error(f"Failed to scrape tweets: {e}")

df = st.session_state["tweets_df"]

if not df.empty:
    st.dataframe(df)

    if st.button("Upload to MongoDB"):
        try:
            store_scraped_data(st.session_state["scraped_word"], df)
            st.success("Uploaded to MongoDB!")
        except Exception as e:
            st.error(f"Failed to upload to MongoDB: {e}")

    st.download_button(
        "Download as CSV",
        df.to_csv(index=False).encode("utf-8"),
        file_name="tweets.csv",
        mime="text/csv",
    )

    st.download_button(
        "Download as JSON",
        df.to_json(orient="records", lines=True).encode("utf-8"),
        file_name="tweets.json",
        mime="application/json",
    )
