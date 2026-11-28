import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
st.set_page_config(
    page_title="E-Commerce Sentiment Explorer",
    layout="wide")
# Dashboard title
st.title("E-Commerce Product Rating & Sentiment Explorer")
st.write(
    "Analyze customer reviews, product ratings, "
    "and customer sentiments.")
data = pd.read_csv("outputs/cleaned_reviews.csv")
# Display dataset
st.subheader("Customer Reviews Dataset")
st.dataframe(data.head(10))
st.subheader("Dataset Information")
col1, col2 = st.columns(2)
with col1:
    st.metric("Total Reviews", len(data))

with col2:
    st.metric("Average Rating", round(data["Rating"].mean(), 2))
# Sentiment Analysis Section
st.subheader("Customer Sentiment Analysis")
sentiment_counts = data["Sentiment"].value_counts()
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(
        "Positive Reviews",
        sentiment_counts.get("Positive", 0))
with col2:
    st.metric(
        "Negative Reviews",
        sentiment_counts.get("Negative", 0) )
with col3:
    st.metric(
        "Neutral Reviews",
        sentiment_counts.get("Neutral", 0)   )
#  sentiment bar chart
st.subheader("Sentiment Distribution")
st.bar_chart(sentiment_counts)
# Interactive Filters
st.subheader("Explore Customer Reviews")
# Rating filter
selected_ratings = st.sidebar.multiselect(
    "Select Product Ratings",
    options=sorted(data["Rating"].dropna().unique()),
    default=sorted(data["Rating"].dropna().unique()))
# Department filter
selected_departments = st.sidebar.multiselect(
    "Select Department",
    options=sorted(data["Department Name"].dropna().unique()),
    default=sorted(data["Department Name"].dropna().unique()))
# Filter dataset
filtered_data = data[
    (data["Rating"].isin(selected_ratings)) &
    (data["Department Name"].isin(selected_departments))
]
# filtered results
st.write("Filtered Reviews:", len(filtered_data))
st.dataframe(filtered_data.head(20))
# Product Rating Distribution
st.subheader("Product Rating Distribution")
rating_counts = filtered_data["Rating"].value_counts().sort_index()
st.bar_chart(rating_counts)
st.write("This chart shows how many customers gave each product rating.")
# Sentiment by Product Rating
st.subheader("Customer Sentiment by Product Rating")
sentiment_rating = pd.crosstab(
    filtered_data["Rating"],
    filtered_data["Sentiment"])
st.bar_chart(sentiment_rating)
st.write(
    "This chart compares positive, negative, and neutral "
    "reviews across different product ratings.")
# Customer Review Search
st.subheader("Search Customer Reviews")
search_text = st.text_input(
    "Enter a word to search in customer reviews:"
)

if search_text:
    search_results = filtered_data[
        filtered_data["Review Text"].str.contains(
            search_text,
            case=False,
            na=False
        )
    ]

    st.write("Matching Reviews:", len(search_results))
    st.dataframe(search_results)
else:
    st.write("Enter a word to find matching customer reviews.")
# Review Length Analysis

st.subheader("Customer Review Length Analysis")

# Calculate the number of words in each review
filtered_data["Review Length"] = (
    filtered_data["Review Text"]
    .fillna("")
    .astype(str)
    .str.split()
    .str.len()
)
# Display review length statistics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average Review Length",
        round(filtered_data["Review Length"].mean(), 2)
    )

with col2:
    st.metric(
        "Longest Review",
        filtered_data["Review Length"].max()
    )

with col3:
    st.metric(
        "Shortest Review",
        filtered_data["Review Length"].min()
    )

# Display chart
st.subheader("Review Length Distribution")

st.histogram if False else None

# Review Length Histogram

fig, ax = plt.subplots(figsize=(10, 5))

ax.hist(
    filtered_data["Review Length"],
    bins=10,
    edgecolor="black"
)
ax.set_title("Distribution of Customer Review Length")
ax.set_xlabel("Number of Words")
ax.set_ylabel("Number of Reviews")
st.pyplot(fig)
plt.close(fig)
# Customer Review Word Cloud
st.subheader("Most Frequently Used Words in Reviews")
review_text = " ".join(
    filtered_data["Review Text"].dropna().astype(str))
if review_text.strip():

    wordcloud = WordCloud(
        width=1000,
        height=500,
        background_color="white"
    ).generate(review_text)

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")

    st.pyplot(fig)
    plt.close(fig)
else:
    st.write("No reviews available for the selected filters.")