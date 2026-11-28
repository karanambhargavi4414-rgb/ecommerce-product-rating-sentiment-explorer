
A Python project to analyze e-commerce product ratings and customer reviews to understand customer opinions.

## Objectives
- Clean and analyze customer reviews.
- Identify positive, negative, and neutral sentiments.
- Analyze product ratings and review lengths.
- Find frequently used words in reviews.
- Visualize customer feedback.

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- NLTK (VADER)
- SciPy
- WordCloud
- Streamlit

## Project Structure

```text
ecommerce-product-rating-sentiment-explorer/
│
├── dataset/
├── outputs/
│   ├── cleaned_reviews.csv
│   ├── rating_histogram.png
│   ├── sentiment_bar_chart.png
│   ├── sentiment_pie_chart.png
│   └── wordcloud.png
│
├── main.py
├── app.py
├── e_commerce.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Features
- Data cleaning and preprocessing.
- Customer sentiment analysis using VADER.
- Rating and sentiment visualizations.
- Review length analysis.
- ANOVA statistical analysis.
- Word cloud generation.
- Interactive dashboard with filters and review search.

## Dataset
Women's E-Commerce Clothing Reviews dataset from Kaggle.

## How to Run

**1. Install required libraries**
pip install -r requirements.txt
**2. Run the analysis**
python3 main.py
**3. Start the dashboard**
streamlit run app.py
## Conclusion
This project helps understand customer feedback through sentiment analysis, ratings, and visualizations. The interactive dashboard makes it easier to explore customer reviews.
## Live Demo

You can access the deployed application here:

[Click here to open E-Commerce Product Rating & Sentiment Explorer](https://ecommerce-appuct-rating-sentiment-explorer-yfgnkfy5etm6vmvkyr2.streamlit.app/)