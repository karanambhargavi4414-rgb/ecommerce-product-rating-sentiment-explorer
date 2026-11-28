# E-Commerce Product Rating & Sentiment Explorer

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

ecommerce-product-rating-sentiment/
│
├── dataset/          # Original dataset
├── outputs/          # Cleaned dataset and visualizations
├── .venv/            # Python virtual environment
├── main.py           # Data cleaning and analysis
├── app.py            # Streamlit dashboard
├── requirements.txt  # Required libraries
├── README.md         # Project documentation
└── .gitignore        # Files excluded from Git

## Features
- Data cleaning and preprocessing.
- Customer sentiment analysis.
- Rating and sentiment visualizations.
- Review length analysis.
- ANOVA statistical analysis.
- Word cloud generation.
- Interactive dashboard with filters and review search.

## Dataset : 
Women's E-Commerce Clothing Reviews dataset from Kaggle.
## How to Run :
Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the analysis:

```bash
python3 main.py
```

Start the dashboard:

```bash
streamlit run app.py
```

## Conclusion : 
This project helps understand customer feedback through sentiment analysis, ratings, and visualizations. The interactive dashboard makes it easier to explore customer reviews.