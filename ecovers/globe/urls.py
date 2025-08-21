from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("earth/", views.earth, name="earth"),
    path("chatbot/", views.chatbot, name="chatbot"),  # 👈 new route
]
