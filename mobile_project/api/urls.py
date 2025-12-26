# mobile_project/api/urls.py
from django.urls import path
from .views import AddReviewView, SearchView, ApiRootView, RegisterView

urlpatterns = [
    path('', ApiRootView.as_view()),      
    path('review/', AddReviewView.as_view()),
    path('search/', SearchView.as_view()),
    path('register/', RegisterView.as_view()),  # 👈 new endpoint
]
