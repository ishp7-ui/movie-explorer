import tkinter as tk
from tkinter import messagebox
from api import search_movies, get_movie_details

BG = "#1e1e1e"
FG = "#ffffff"
ACCENT = "#4CAF50"
CARD = "#2a2a2a"

class MovieApp:
    def __init__(self, root):
        self.root = root
        self.root.title(" Movie Explorer")
        self.root.geometry("800x550")
        self.root.configure(bg=BG)

        # Title
        tk.Label(
            root,
            text=" Movie Explorer",
            bg=BG,
            fg=ACCENT,
            font=("Segoe UI", 22, "bold")
        ).pack(pady=10)

        # Search frame
        search_frame = tk.Frame(root, bg=BG)
        search_frame.pack(pady=10)

        self.search_entry = tk.Entry(
            search_frame,
            width=35,
            font=("Segoe UI", 14)
        )
        self.search_entry.pack(side=tk.LEFT, padx=10)

        self.search_btn = tk.Button(
            search_frame,
            text="Search",
            font=("Segoe UI", 12, "bold"),
            bg=ACCENT,
            fg="white",
            relief="flat",
            command=self.search
        )
        self.search_btn.pack(side=tk.LEFT)

        # Main content
        content = tk.Frame(root, bg=BG)
        content.pack(fill="both", expand=True, padx=20, pady=10)

        # Results list
        left = tk.Frame(content, bg=CARD)
        left.pack(side=tk.LEFT, fill="y", padx=(0, 10))

        tk.Label(
            left,
            text="Search Results",
            bg=CARD,
            fg=FG,
            font=("Segoe UI", 12, "bold")
        ).pack(pady=5)

        self.results_list = tk.Listbox(
            left,
            width=35,
            height=18,
            bg=CARD,
            fg=FG,
            font=("Segoe UI", 11),
            selectbackground=ACCENT,
            borderwidth=0,
            highlightthickness=0
        )
        self.results_list.pack(padx=10, pady=10)
        self.results_list.bind("<<ListboxSelect>>", self.show_details)

        # Details panel
        right = tk.Frame(content, bg=CARD)
        right.pack(side=tk.RIGHT, fill="both", expand=True)

        tk.Label(
            right,
            text="Movie Details",
            bg=CARD,
            fg=FG,
            font=("Segoe UI", 12, "bold")
        ).pack(pady=5)

        self.details_text = tk.Text(
            right,
            wrap="word",
            bg=CARD,
            fg=FG,
            font=("Segoe UI", 11),
            borderwidth=0,
            highlightthickness=0
        )
        self.details_text.pack(fill="both", expand=True, padx=10, pady=10)

        self.movies = []

    def search(self):
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showwarning("Input Error", "Enter a movie name")
            return

        self.results_list.delete(0, tk.END)
        self.details_text.delete("1.0", tk.END)

        self.movies = search_movies(query)

        if not self.movies:
            messagebox.showinfo("No Results", "No movies found")
            return

        for movie in self.movies:
            self.results_list.insert(
                tk.END, f"{movie['Title']} ({movie['Year']})"
            )

    def show_details(self, event):
        if not self.results_list.curselection():
            return

        index = self.results_list.curselection()[0]
        imdb_id = self.movies[index]["imdbID"]
        details = get_movie_details(imdb_id)

        self.details_text.delete("1.0", tk.END)
        self.details_text.insert(
            tk.END,
            f"{details.get('Title')}\n"
            f"{'=' * len(details.get('Title', ''))}\n\n"
            f" Year: {details.get('Year')}\n"
            f" Rating: {details.get('imdbRating')}\n"
            f" Genre: {details.get('Genre')}\n\n"
            f" Plot:\n{details.get('Plot')}"
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = MovieApp(root)
    root.mainloop()
