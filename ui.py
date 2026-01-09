def show_search_results(movies):
    print("\n🔍 Search Results:\n")
    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie['Title']} ({movie['Year']})")

def show_movie_details(movie):
    print("\n🎬 Movie Details\n")
    print(f"Title       : {movie.get('Title')}")
    print(f"Year        : {movie.get('Year')}")
    print(f"Genre       : {movie.get('Genre')}")
    print(f"Director    : {movie.get('Director')}")
    print(f"Actors      : {movie.get('Actors')}")
    print(f"IMDb Rating : {movie.get('imdbRating')}")
    print("\nPlot:\n")
    print(movie.get("Plot"))
