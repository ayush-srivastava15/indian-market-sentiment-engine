from django.db import models

class NewsArticle(models.Model):
    title = models.CharField(max_length=500, unique=True)
    source = models.CharField(max_length=100)
    sentiment_score = models.FloatField()
    sentiment_label = models.CharField(max_length=20)  # Bullish, Bearish, Neutral
    scraped_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sentiment_label} | {self.title[:50]}"