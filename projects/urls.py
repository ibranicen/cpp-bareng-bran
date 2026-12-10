from django.urls import path
from . import views

urlpatterns = [
    path('', views.project_list_view, name='project_list'),
    path('buat/', views.project_create_view, name='project_create'),
    path('<int:project_id>/', views.project_detail_view, name='project_detail'),
    path('review/', views.review_dashboard_view, name='review_dashboard'),
    path('review/<int:submission_id>/', views.review_detail_view, name='review_detail'),
]