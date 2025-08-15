import requests
import os
from dotenv import load_dotenv

load_dotenv()
OMDB_API_KEY = os.getenv('OMDB_API_KEY')


def get_weekly_recommendation():
    # Example: Get a top-rated movie (hardcoded or by search, as OMDb does not provide a top-rated endpoint)
    # You can replace 'Inception' with any logic or list of movies
    url = f"http://www.omdbapi.com/?t=Inception&apikey={OMDB_API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        movie = response.json()
        if movie.get('Response') == 'True':
            return f"🎬 {movie['Title']}\nYear: {movie['Year']}\nIMDB Rating: {movie['imdbRating']}\nPlot: {movie['Plot']}"
    return "No recommendation available this week."
