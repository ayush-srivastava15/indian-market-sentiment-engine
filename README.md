# 📈 Real-Time Indian Financial Market News & Sentiment Analysis Engine

An automated ETL Data Pipeline and RESTful API backend built with **Django** and **NLTK (VADER Sentiment)** that extracts live financial headlines from Indian markets (Economic Times), calculates real-time market sentiment (Bullish/Bearish/Neutral), and exposes structured endpoints for quantitative trading dashboards.

---

## ⚡ Core Features

* **Automated News Scraping:** Parses XML/RSS news feeds using `BeautifulSoup4` with duplicate headline filtering.
* **VADER NLP Sentiment Scoring:** Evaluates text polarity to assign compound sentiment scores (`Bullish` if > 0.05, `Bearish` if < -0.05).
* **Django ORM Time-Series Storage:** Persists historical news headlines, sentiment scores, and timestamps into relational storage.
* **REST API Endpoint:** Returns real-time market mood analytics (bullish percentage, bearish percentage, and raw article logs).

---

## 🛠️ Tech Stack

* **Backend Framework:** Django, Django REST Framework (DRF)
* **NLP & Data Scraping:** BeautifulSoup4, Requests, VADER Sentiment Analysis
* **Database:** SQLite / PostgreSQL
* **Language:** Python 3.10+

---

## 🚀 Quickstart

```bash
# Clone repository
git clone [https://github.com/ayush-srivastava15/indian-market-sentiment-engine.git](https://github.com/ayush-srivastava15/indian-market-sentiment-engine.git)
cd indian-market-sentiment-engine

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Start development server
python manage.py runserver
Navigate to http://127.0.0.1:8000/api/sentiment-summary/ to test the API.

👨‍💻 Author
Ayush Srivastava

GitHub: @ayush-srivastava15