from rest_framework.views import APIView
from rest_framework.response import Response
from .models import NewsArticle
from .scraper import fetch_and_analyze_news

class MarketSentimentSummaryView(APIView):
    def get(self, request):
        fetch_and_analyze_news()
        
        total = NewsArticle.objects.count()
        bullish = NewsArticle.objects.filter(sentiment_label="Bullish").count()
        bearish = NewsArticle.objects.filter(sentiment_label="Bearish").count()
        neutral = NewsArticle.objects.filter(sentiment_label="Neutral").count()
        
        recent_articles = list(NewsArticle.objects.order_by('-scraped_at')[:5].values(
            'title', 'sentiment_label', 'sentiment_score', 'source', 'scraped_at'
        ))
        
        bullish_pct = round((bullish / total * 100), 2) if total > 0 else 0
        bearish_pct = round((bearish / total * 100), 2) if total > 0 else 0
        
        return Response({
            "status": "success",
            "market_summary": {
                "total_analyzed": total,
                "bullish_count": bullish,
                "bearish_count": bearish,
                "neutral_count": neutral,
                "bullish_percentage": f"{bullish_pct}%",
                "bearish_percentage": f"{bearish_pct}%"
            },
            "latest_news": recent_articles
        })