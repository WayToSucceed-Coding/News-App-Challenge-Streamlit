import streamlit as st
import requests

st.set_page_config(page_title="News App", page_icon="📰",layout="wide")

st.title("📰 Latest News Headlines")

categories = {
    "Top Stories": "https://feeds.bbci.co.uk/news/rss.xml",
    "World": "https://feeds.bbci.co.uk/news/world/rss.xml",
    "Business": "https://feeds.bbci.co.uk/news/business/rss.xml",
    "Technology": "https://feeds.bbci.co.uk/news/technology/rss.xml",
    "Health": "https://feeds.bbci.co.uk/news/health/rss.xml",
    "Entertainment": "https://feeds.bbci.co.uk/news/entertainment_and_arts/rss.xml",
    "Science": "https://feeds.bbci.co.uk/news/science_and_environment/rss.xml",
    "Sports": "https://feeds.bbci.co.uk/sport/rss.xml"
}

selected_category = st.selectbox("Choose a news category:", list(categories.keys()))

url = f"https://api.rss2json.com/v1/api.json?rss_url={categories[selected_category]}"

# Fetch and display news
with st.spinner("Fetching latest news..."):
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()

        if "items" in data:
            st.subheader(f"Latest {selected_category} News")
            for item in data["items"][:10]:
                st.markdown(f"### {item["title"]}")
                st.write(item["description"][:150] + "...")
                st.markdown(f"[Read more]({item['link']})")
                st.divider()
        else:
            st.warning("No news items found.")
    else:
        st.error("Failed to fetch data. Check your internet connection or try again later.")

