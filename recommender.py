import requests
import os
from dotenv import load_dotenv

load_dotenv()
TMDB_API_KEY = os.getenv('TMDB_API_KEY')


def get_weekly_recommendation():
    url = f"https://api.themoviedb.org/3/movie/top_rated?api_key={TMDB_API_KEY}&language=en-US&page=1"
    response = requests.get(url)
    if response.status_code == 200:
        movies = response.json().get('results', [])
        if movies:
            movie = movies[0]
            return f"🎬 {movie['title']}\nRating: {movie['vote_average']}\nOverview: {movie['overview']}"
    return "No recommendation available this week."
