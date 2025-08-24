from django.shortcuts import render

# Create your views here.
# views.py (chatbot app)

import json
from django.http import JsonResponse
from django.shortcuts import render
from .mood_analyzer import mood_analyzer

# Render the chatbot homepage
def chatbot_home(request):
    return render(request, 'index.html')

def analyze_mood(request):
    if request.method == "POST":
        data = json.loads(request.body)
        message = data.get("message", "")

        # Analyze the mood using the sentiment model
        mood = mood_analyzer.analyze_mood(message)

        # Generate a response based on the user's mood
        if mood["label"] == "POSITIVE":
            if mood["score"] > 0.9:
                response = "That's fantastic to hear! It sounds like you're having a great day."
            else:
                response = "I'm glad you're feeling positive. What's been the best part of your day?"
        elif mood["label"] == "NEGATIVE":
            if mood["score"] > 0.9:
                response = "I'm really sorry to hear that you're feeling this way. Please know that it's okay to not be okay. Talking about it can sometimes help."
            else:
                response = "It sounds like you're going through a tough time. Remember to be kind to yourself. Would you like to talk more about what's on your mind?"
        else:
            response = "Thanks for sharing. It's completely normal to have neutral days. Is there anything you'd like to talk about?"

        return JsonResponse({"response": response})


