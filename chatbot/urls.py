


from django.urls import path
from . import views

urlpatterns = [
    path("", views.chatbot_home, name="chatbot_home"),  # Root URL to render index.html
    path("analyze_mood/", views.analyze_mood, name="analyze_mood"),  # Analyze mood URL
]
