from django.contrib import admin
from .models import Reminder, ChatHistory

@admin.register(Reminder)
class ReminderAdmin(admin.ModelAdmin):
    list_display = ['message', 'reminder_time', 'is_completed', 'created_at']
    list_filter = ['is_completed', 'created_at']

@admin.register(ChatHistory)
class ChatHistoryAdmin(admin.ModelAdmin):
    list_display = ['user_message', 'ai_response', 'timestamp']
    list_filter = ['timestamp']