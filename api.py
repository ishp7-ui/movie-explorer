import requests

API_KEY = "57f3784a"
BASE_URL = "https://www.omdbapi.com/"

def search_movies(query):
    try:
        params = {
            "apikey": API_KEY,
            "s": query,
            "type": "movie"
        }
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("Response") == "True":
            return data.get("Search", [])
        else:
            return []

    except requests.exceptions.RequestException:
        print("\n❌ Network error: Cannot reach OMDb.")
        return []

def get_movie_details(imdb_id):
    try:
        params = {
            "apikey": API_KEY,
            "i": imdb_id,
            "plot": "full"
        }
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print("\n❌ Network error: Cannot fetch movie details.")
        return {}
