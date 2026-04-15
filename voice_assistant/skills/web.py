"""Web search and browsing skills"""
import requests
import webbrowser
from datetime import datetime
import json

def search(query):
    """Search the web using DuckDuckGo"""
    try:
        from duckduckgo_search import DDGS
        results = []
        with DDGS() as ddgs:
            for result in ddgs.text(query, max_results=5):
                results.append(f"{result['title']}\n  {result['href']}")

        if not results:
            return f"No results found for: {query}"

        return f"Search results for '{query}':\n\n" + "\n\n".join(results)
    except ImportError:
        # Fallback to simple search
        url = f"https://duckduckgo.com/?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        return f"Opened search in browser: {query}"
    except Exception as e:
        return f"Search error: {e}"

def weather(location=None):
    """Get weather info - simplified version"""
    if not location:
        location = "local weather"

    try:
        # Using wttr.in - free weather service
        url = f"https://wttr.in/{location}?format=j1"
        response = requests.get(url, timeout=5)
        data = response.json()

        current = data['current_condition'][0]
        temp = current['temp_C']
        desc = current['weatherDesc'][0]['value']
        humidity = current['humidity']
        wind = current['windspeedKmph']

        return f"Weather for {location}:\n" \
               f"Temperature: {temp}°C\n" \
               f"Conditions: {desc}\n" \
               f"Humidity: {humidity}%\n" \
               f"Wind: {wind} km/h"
    except Exception as e:
        return f"Could not get weather: {e}"

def open_url(url):
    """Open a URL in the browser"""
    try:
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        webbrowser.open(url)
        return f"Opened: {url}"
    except Exception as e:
        return f"Error opening URL: {e}"

def open_website(name):
    """Open a website by name"""
    sites = {
        'youtube': 'https://youtube.com',
        'google': 'https://google.com',
        'gmail': 'https://gmail.com',
        'facebook': 'https://facebook.com',
        'twitter': 'https://twitter.com',
        'reddit': 'https://reddit.com',
        'github': 'https://github.com',
        'stackoverflow': 'https://stackoverflow.com',
        'netflix': 'https://netflix.com',
        'spotify': 'https://spotify.com',
        'amazon': 'https://amazon.com',
        'wikipedia': 'https://wikipedia.org',
    }

    url = sites.get(name.lower())
    if url:
        webbrowser.open(url)
        return f"Opened {name}"
    else:
        return f"Unknown website: {name}. Try: {', '.join(sites.keys())}"

def get_news():
    """Get latest news headlines"""
    try:
        url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=demo"
        response = requests.get(url, timeout=5)
        data = response.json()

        if 'articles' in data:
            headlines = []
            for article in data['articles'][:5]:
                headlines.append(f"- {article['title']}")
            return "Top headlines:\n" + "\n".join(headlines)
        else:
            return "Could not fetch news"
    except:
        # Fallback to Wikipedia news
        return search("top news today")