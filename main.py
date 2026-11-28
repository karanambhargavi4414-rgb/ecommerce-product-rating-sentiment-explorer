import pandas as pd
import re
import nltk
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from scipy import stats
from nltk.sentiment.vader import SentimentIntensityAnalyzer
data = pd.read_csv("dataset/Womens Clothing E-Commerce Reviews.csv")
print("First 5 rows:")
print(data.head())
print("\nDataset Information:")
print(data.info())
print("\nDataset Shape:")
print(data.shape)
print("\nMissing Values:")
print(data.isnull().sum())
# Remove duplicate rows
data = data.drop_duplicates()
data = data.drop(columns=["Unnamed: 0"], errors="ignore")
data["Review Text"] = data["Review Text"].fillna("")
data["Title"] = data["Title"].fillna("No Title")
data["Title"] = data["Title"].replace(
    ["None", "nan", ""],
    "No Title"
)
data = data.dropna(subset=["Rating"])
data["Review Text"] = data["Review Text"].str.strip()
data["Title"] = data["Title"].str.strip()
# Regex Text Cleaning

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

# Apply Regex cleaning to customer reviews
data["Cleaned Review"] = data["Review Text"].apply(clean_text)

print("\nOriginal and Cleaned Reviews:")
print(data[["Review Text", "Cleaned Review"]].head())

print("\nRegex Text Cleaning Completed Successfully!")
data["Division Name"] = data["Division Name"].fillna("Unknown")
data["Department Name"] = data["Department Name"].fillna("Unknown")
data["Class Name"] = data["Class Name"].fillna("Unknown")
print("\nMissing Values After Cleaning:")
print(data.isnull().sum())
print("\nCleaned Dataset Shape:")
print(data.shape)
print("\nData Cleaning Completed Successfully!")
from nltk.sentiment.vader import SentimentIntensityAnalyzer
nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()
data["Sentiment Score"] = data["Review Text"].apply(
    lambda text: sia.polarity_scores(text)["compound"])
def get_sentiment(score):
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

data["Sentiment"] = data["Sentiment Score"].apply(get_sentiment)
print("\nSentiment Analysis Results:")
print(data[["Review Text", "Sentiment Score", "Sentiment"]].head())
print("\nSentiment Distribution:")
print(data["Sentiment"].value_counts())
print("\nSentiment Analysis Completed Successfully")
# Bar Chart
import matplotlib.pyplot as plt
sentiment_counts = data["Sentiment"].value_counts()
plt.figure(figsize=(8, 5))
sentiment_counts.plot(kind="bar")
plt.title("Distribution of Customer Sentiments")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/sentiment_bar_chart.png")
plt.show()
#  Pie Chart
sentiment_counts = data["Sentiment"].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(
    sentiment_counts.values,
    labels=sentiment_counts.index,
    autopct="%1.1f%%",
    startangle=90)
plt.title("Percentage of Customer Sentiments")
plt.savefig("outputs/sentiment_pie_chart.png")
plt.show()
# Histogram-rating
plt.figure(figsize=(8, 5))
plt.hist(data["Rating"], bins=5, edgecolor="black")
plt.title("Distribution of Product Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Reviews")
plt.xticks([1, 2, 3, 4, 5])
plt.tight_layout()
plt.savefig("outputs/rating_histogram.png")
plt.show()
# Word Cloud Visualization
text = " ".join(data["Review Text"].dropna().astype(str))
wordcloud = WordCloud(
    width=1000,
    height=500,
    background_color="white").generate(text)
plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Most Frequently Used Words in Customer Reviews")
plt.savefig("outputs/wordcloud.png")
plt.show()
# Review Length Analysis-This helps us understand how many words customers use when writing product reviews.
data["Review Length"] = data["Review Text"].astype(str).apply(
    lambda text: len(text.split()))
print("\nReview Length Analysis:")
print(data[["Review Text", "Review Length"]].head())
print("\nAverage Review Length:")
print(data["Review Length"].mean())
print("\nMaximum Review Length:")
print(data["Review Length"].max())
print("\nMinimum Review Length:")
print(data["Review Length"].min())
print("\nReview Length Analysis Completed Successfully")
# ANOVA Analysis-analysis of varainces:
rating_groups = [
    group["Review Length"].values
    for rating, group in data.groupby("Rating")
]
f_value, p_value = stats.f_oneway(*rating_groups)
print("\nANOVA Analysis Results:")
print("F-value:", f_value)
print("P-value:", p_value)
if p_value < 0.05:
    print("There is a significant difference in review length across ratings.")
else:
    print("There is no significant difference in review length across ratings.")
print("\nANOVA Analysis Completed Successfully")
# Save final dataset with all analysis columns
data.to_csv("outputs/cleaned_reviews.csv", index=False)

print("\nFinal Dataset Saved Successfully!")
print(data.columns)