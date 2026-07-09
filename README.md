\# Twitter Scraper Project



\## Overview



A modular Streamlit web app that lets you scrape tweets (using `snscrape`), display them, save to MongoDB, and download as CSV/JSON—all with a friendly GUI.



\## Features



\- Scrape tweets by keyword/hashtag, date range, and count limit

\- All required fields: date, id, url, content, user, reply/retweet/like count, language, source

\- Store your data in MongoDB for later retrieval

\- Download results in CSV or JSON format

\- Import a CSV export from Xquik x-twitter-scraper when live scraping is blocked

\- Clean, modular code (`scraper.py`, `db.py`, `exporter.py`, `app.py`)



\## Quickstart



1\. \*\*Install dependencies:\*\*

&nbsp;   ```

&nbsp;   pip install -r requirements.txt

&nbsp;   ```



2\. \*\*Set up MongoDB:\*\*

&nbsp;   - Install MongoDB Community Edition locally and ensure it's running (default port 27017).

&nbsp;   - Optionally use MongoDB Compass for visual management.



3\. \*\*Run the app:\*\*

&nbsp;   ```

&nbsp;   streamlit run app.py

&nbsp;   ```



4\. \*\*Usage:\*\*

&nbsp;   - Enter your keyword/hashtag, start and end dates (use dates in the past), and tweet count limit.

&nbsp;   - Click "Scrape" to fetch tweets.

&nbsp;   - Or upload a CSV from
        [Xquik x-twitter-scraper](https://github.com/Xquik-dev/x-twitter-scraper).
        The app accepts `content`, `text`, `tweet_text`, `full_text`, or `body`.

&nbsp;   - When results appear, use "Upload to MongoDB" or download as needed.



\## Notes



\- Due to ongoing changes in Twitter's data access policies, scraping may be blocked by Twitter at any time, even with snscrape. If scraping fails, try different dates or keywords, or check for updates to `snscrape`.

\- If unsuccessful, you can demonstrate the other app features using sample (manually created) data.

\- The app keeps the latest result in Streamlit session state, so MongoDB upload
  and download buttons still work after Streamlit reruns the script.



\## Structure




