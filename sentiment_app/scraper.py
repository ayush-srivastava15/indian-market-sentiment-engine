import requests
from bs4 import BeautifulSoup
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from .models import NewsArticle

analyzer = SentimentIntensityAnalyzer()

def fetch_and_analyze_news():
    url = "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.content, features='xml')
        items = soup.find_all('item')
        new_articles = 0

        for item in items[:20]:
            title = item.title.text.strip() if item.title else ""
            if not title or NewsArticle.objects.filter(title=title).exists():
                continue
                
            # Calculate Sentiment Score using VADER NLP
            vs = analyzer.polarity_scores(title)
            compound = vs['compound']
            
            if compound >= 0.05:
                label = "Bullish"
            elif compound <= -0.05:
                label = "Bearish"
            else:
                label = "Neutral"
                
            NewsArticle.objects.create(
                title=title,
                source="Economic Times Markets",
                sentiment_score=compound,
                sentiment_label=label
            )
            new_articles += 1
            
        return f"Successfully processed. Added {new_articles} new articles."
    except Exception as e:
        return f"Error running scraper: {str(e)}"