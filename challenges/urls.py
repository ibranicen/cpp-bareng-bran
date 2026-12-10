from django.urls import path
from . import views

urlpatterns = [
    path('submit/<int:challenge_id>/', views.submit_challenge_view, name='submit_challenge'),
]