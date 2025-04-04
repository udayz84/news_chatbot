import os
import requests

# Get API keys and URLs from environment variables
API_KEY = os.getenv('NEXT_PUBLIC_GROQ_API_KEY')
NEWS_API_KEY = os.getenv('NEXT_PUBLIC_NEWS_API_KEY')
GROQ_API_URL = os.getenv('NEXT_PUBLIC_GROQ_API_URL')
NEWS_API_URL = os.getenv('NEXT_PUBLIC_NEWS_API_URL')

def get_ai_response(prompt):
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {API_KEY}',
    }
    
    data = {
        'model': 'mixtral-8x7b-32768',
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.7,
        'max_tokens': 1000
    }
    
    response = requests.post(GROQ_API_URL, headers=headers, json=data)
    return response.json()

def get_news(query):
    params = {
        'q': query,
        'apiKey': NEWS_API_KEY,
        'language': 'en',
        'sortBy': 'publishedAt',
        'pageSize': 5
    }
    
    response = requests.get(NEWS_API_URL, params=params)
    return response.json()

def get_combined_response(prompt, news_query):
    news_data = get_news(news_query)
    ai_response = get_ai_response(prompt)
    
    return {
        'news': news_data,
        'ai_response': ai_response
    } 