import pandas as pd
import nltk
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
data["Title"] = data["Title"].fillna("")
data = data.dropna(subset=["Rating"])
data["Review Text"] = data["Review Text"].str.strip()
data["Title"] = data["Title"].str.strip()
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
    lambda text: sia.polarity_scores(text)["compound"]
)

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

print("\nSentiment Analysis Completed Successfully!")