from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from datetime import datetime
import dateparser
from .models import Reminder, ChatHistory

def home(request):
    """Home page with chat interface"""
    return render(request, 'assistant/home.html')

@csrf_exempt
def process_message(request):
    """Process user message and return AI response"""
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message', '').lower()
        
        # Simple intent detection
        response = {}
        
        if 'alarm' in user_message or 'reminder' in user_message:
            # Extract time from message
            parsed_time = dateparser.parse(user_message)
            
            if parsed_time:
                # Save reminder
                Reminder.objects.create(
                    message=user_message,
                    reminder_time=parsed_time,
                )
                response = {
                    'type': 'reminder',
                    'message': f'✅ Reminder set for {parsed_time.strftime("%B %d, %Y at %I:%M %p")}',
                    'time': parsed_time.isoformat()
                }
            else:
                response = {
                    'type': 'error',
                    'message': '⚠️ Could not understand the time. Try "tomorrow 7 AM"'
                }
        
        elif 'hello' in user_message or 'hi' in user_message:
            response = {
                'type': 'greeting',
                'message': 'Hello! I am Jini 😊 How can I help you today?'
            }
        
        else:
            # Default AI response
            response = {
                'type': 'chat',
                'message': f'You said: {user_message}'
            }
        
        # Save chat history
        ChatHistory.objects.create(
            user_message=user_message,
            ai_response=response['message']
        )
        
        return JsonResponse(response)
    
    return JsonResponse({'error': 'Invalid request'}, status=400)

def get_reminders(request):
    """Get all pending reminders"""
    reminders = Reminder.objects.filter(is_completed=False).order_by('reminder_time')
    data = [{
        'id': r.id,
        'message': r.message,
        'time': r.reminder_time.isoformat(),
    } for r in reminders]
    
    return JsonResponse({'reminders': data})