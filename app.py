from api import search_movies, get_movie_details
from ui import show_search_results, show_movie_details

def main():
    print(" Movie Search CLI (OMDb) ")

    while True:
        query = input("\nEnter movie name (or 'q' to quit): ")
        if query.lower() == "q":
            print("Goodbye ")
            break

        movies = search_movies(query)

        if not movies:
            print(" No movies found.")
            continue

        show_search_results(movies)

        try:
            choice = int(input("\nSelect movie number: "))
            selected_movie = movies[choice - 1]
        except (ValueError, IndexError):
            print("Invalid selection.")
            continue

        details = get_movie_details(selected_movie["imdbID"])
        show_movie_details(details)

if __name__ == "__main__":
    main()
