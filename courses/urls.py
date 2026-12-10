from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list_view, name='course_list'),
    path('<slug:slug>/', views.lesson_detail_view, name='lesson_detail'),
    path('<slug:slug>/toggle-complete/', views.toggle_lesson_complete, name='toggle_lesson_complete'),
]