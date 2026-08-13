from django.urls import path
from .views import MarketSentimentSummaryView

urlpatterns = [
    path('api/sentiment-summary/', MarketSentimentSummaryView.as_view(), name='sentiment_summary'),
]