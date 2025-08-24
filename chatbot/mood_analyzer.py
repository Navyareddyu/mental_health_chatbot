from transformers import pipeline

class MoodAnalyzer:
    def __init__(self):
        self.sentiment_model = pipeline("sentiment-analysis")

    def analyze_mood(self, message):
        return self.sentiment_model(message)[0]

mood_analyzer = MoodAnalyzer()
