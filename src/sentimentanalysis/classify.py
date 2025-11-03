from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
_analyzer = SentimentIntensityAnalyzer()
def sentiment_score(text: str) -> float:
    if not text or not text.strip(): return 0.0
    s = _analyzer.polarity_scores(text); return float(s.get("compound", 0.0))
