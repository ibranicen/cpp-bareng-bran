from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_room_view, name='chat_home'),
    path('room/<str:room_name>/', views.chat_room_view, name='chat_room'),
    path('api/<str:room_name>/fetch/', views.fetch_messages_view, name='chat_fetch'),
    path('api/<str:room_name>/send/', views.send_message_view, name='chat_send'),
    path('api/delete/<int:message_id>/', views.delete_message_view, name='chat_delete'),
]