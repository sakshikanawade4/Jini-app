from django.urls import path
from .views import home, process_message, get_reminders

urlpatterns = [
    path('', home, name='home'),
    path('api/message/', process_message, name='process_message'),
    path('api/reminders/', get_reminders, name='get_reminders'),
]