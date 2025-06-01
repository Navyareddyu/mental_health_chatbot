from django.shortcuts import render

# Create your views here.
# views.py (chatbot app)

import json
from django.http import JsonResponse
from transformers import pipeline
from django.shortcuts import render
# Pretrained sentiment analysis model
sentiment_model = pipeline("sentiment-analysis")


# Render the chatbot homepage
def chatbot_home(request):
    return render(request, 'index.html')

def analyze_mood(request):
    if request.method == "POST":
        data = json.loads(request.body)
        message = data.get("message", "")

        # Analyze the mood using the sentiment model
        mood = sentiment_model(message)[0]

        # Generate a response based on the user's mood
        if mood["label"] == "POSITIVE":
            response = "I'm glad you're feeling good! Keep up the positivity!"
        elif mood["label"] == "NEGATIVE":
            response = "I'm sorry you're feeling down. Maybe some breathing exercises would help?"
        else:
            response = "It's important to express how you feel. I'm here to listen."

        return JsonResponse({"response": response})


