import os
import requests
import base64

# Get API keys and URLs from environment variables
ASTROLOGY_API_KEY = os.getenv('NEXT_PUBLIC_FREE_ASTROLOGY_API_KEY')
ASTROLOGY_API_URL = os.getenv('NEXT_PUBLIC_ASTROLOGY_API_URL')
GROQ_API_KEY = os.getenv('NEXT_PUBLIC_GROQ_API_KEY')
GROQ_API_URL = os.getenv('NEXT_PUBLIC_GROQ_API_URL')

def get_kundli_data(date, time, latitude, longitude):
    params = {
        'date': date,
        'time': time,
        'latitude': latitude,
        'longitude': longitude
    }
    
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Basic {ASTROLOGY_API_KEY}',
    }
    
    response = requests.post(ASTROLOGY_API_URL, json=params, headers=headers)
    return response.json()

def get_ai_interpretation(kundli_data):
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {GROQ_API_KEY}',
    }
    
    data = {
        'model': 'mixtral-8x7b-32768',
        'messages': [{'role': 'user', 'content': f'Interpret this kundli data: {kundli_data}'}],
        'temperature': 0.7,
        'max_tokens': 1000
    }
    
    response = requests.post(GROQ_API_URL, headers=headers, json=data)
    return response.json()

def get_combined_kundli_response(date, time, latitude, longitude):
    kundli_data = get_kundli_data(date, time, latitude, longitude)
    ai_interpretation = get_ai_interpretation(kundli_data)
    
    return {
        'kundli_data': kundli_data,
        'ai_interpretation': ai_interpretation
    } 