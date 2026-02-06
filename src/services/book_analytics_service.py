import numpy as np
import matplotlib.pyplot as plt
from src.domain.book import Book

# Ground rules for numpy and matplotlib: 
# 1. Keep numpy and matplotlib in the service layer only.
# - If you see numpy/matplotlib imports anywhere else, this is a design smell!
# 2. Notice how methods take in books, and return normal datatypes NOT ndarrays.
# - This keeps numpy isolated within the service layer.
# 3. Chart methods use matplotlib and call plt.show() to display the chart window.

class BookAnalyticsService:

    def average_price(self, books: list[Book]) -> float:
        prices = np.array([b.price_usd for b in books if b.price_usd is not None], dtype=float)
        if len(prices) == 0:
            return 0.0
        return float(prices.mean())

    def top_rated(self, books: list[Book], min_ratings: int = 50, limit: int = 10):
        valid_books = [b for b in books if b.average_rating is not None and b.ratings_count is not None]
        ratings = np.array([b.average_rating for b in valid_books])
        counts = np.array([b.ratings_count for b in valid_books])

        # Filtered books contains all books that have at least min_ratings ratings
        mask = counts >= min_ratings
        filteredBooks = np.array(valid_books)[mask]
        # now scores is the only ratings for the filtered books
        scores = ratings[mask]
        sorted_idx = np.argsort(scores)[::-1]
        return filteredBooks[sorted_idx].tolist()[:limit]
    
    # value score = rating * log(ratings_count) / price_usd
    def value_scores(self, books: list[Book]) -> dict[str, float]:
        valid_books = [b for b in books 
                       if b.average_rating is not None 
                       and b.ratings_count is not None 
                       and b.price_usd is not None 
                       and b.price_usd > 0]
        
        ratings = np.array([b.average_rating for b in valid_books])
        counts = np.array([b.ratings_count for b in valid_books])
        prices = np.array([b.price_usd for b in valid_books])

        scores = (ratings * np.log1p(counts)) / prices
        
        return {
            # zip() iterates over two lists in parallel
            # pairing each book with its corresponding score
            # zip() will stop automatically if one list is shorter
            # if the same key appears more than once, later entries overwrite earlier ones
            book.book_id: float(score)
            for book, score in zip(valid_books, scores)
        }

    def median_price_by_genre(self, books: list[Book]) -> dict[str, float]:
        genres = {}
        for book in books:
            if book.genre is None:
                continue
            if book.genre not in genres:
                genres[book.genre] = []
            if book.price_usd is not None:
                genres[book.genre].append(book.price_usd)
        
        median_prices = {}
        for genre, prices in genres.items():
            if not prices:
                continue
            prices_array = np.array(prices, dtype=float)
            median_prices[genre] = float(np.median(prices_array))
        
        return median_prices
    
    def most_popular_genre_by_year(self, books: list[Book]) -> dict[str, str]:
        """
        Find the most popular genre for each year by total ratings count.
        
        Args:
            books: List of Book objects
            
        Returns:
            Dictionary mapping year (str) -> most popular genre for that year
        """
        year_genres = {}
        for book in books:
            if book.publication_year is None or book.genre is None:
                continue
            
            year = book.publication_year
            if year not in year_genres:
                year_genres[year] = {}
            
            if book.genre not in year_genres[year]:
                year_genres[year][book.genre] = 0
            year_genres[year][book.genre] += book.ratings_count or 0
        
        most_popular = {}
        for year, genre_scores in year_genres.items():
            if genre_scores:
                most_popular[str(year)] = max(genre_scores, key=genre_scores.get)
        
        return most_popular

    # --- Chart / Visualization Methods ---

    def chart_genre_distribution(self, books: list[Book]):
        """Bar chart showing which genres are most common."""
        genre_counts = {}
        for book in books:
            if book.genre is None:
                continue
            genre_counts[book.genre] = genre_counts.get(book.genre, 0) + 1

        if not genre_counts:
            print("No genre data available to chart.")
            return

        genres = list(genre_counts.keys())
        counts = list(genre_counts.values())

        plt.figure(figsize=(12, 6))
        plt.bar(genres, counts)
        plt.xlabel("Genre")
        plt.ylabel("Count")
        plt.title("Most Common Genres")
        plt.tight_layout()
        plt.show()

    def chart_top_genres_by_rating(self, books: list[Book], m: int = 50):
        """Bar chart showing which genres tend to be rated highest using Bayesian Average."""
        valid_books = [b for b in books 
                       if b.average_rating is not None 
                       and b.ratings_count is not None 
                       and b.genre is not None]

        if not valid_books:
            print("No valid rating data available to chart.")
            return

        # Aggregate per genre
        genre_data = {}
        for book in valid_books:
            if book.genre not in genre_data:
                genre_data[book.genre] = {"total_points": 0.0, "total_ratings": 0}
            genre_data[book.genre]["total_points"] += book.average_rating * book.ratings_count
            genre_data[book.genre]["total_ratings"] += book.ratings_count

        # Global average
        total_points = sum(d["total_points"] for d in genre_data.values())
        total_ratings = sum(d["total_ratings"] for d in genre_data.values())
        global_avg = total_points / total_ratings if total_ratings > 0 else 0

        # Bayesian average per genre
        bayes = {}
        for genre, data in genre_data.items():
            n = data["total_ratings"]
            genre_avg = data["total_points"] / n if n > 0 else 0
            bayes[genre] = (n / (n + m)) * genre_avg + (m / (n + m)) * global_avg

        # Sort and take top 10
        sorted_genres = sorted(bayes.items(), key=lambda x: x[1])
        top = sorted_genres[-10:]

        genres = [g for g, _ in top]
        scores = [s for _, s in top]

        plt.figure(figsize=(10, 6))
        plt.barh(genres, scores, color="C0")
        plt.xlabel("Bayesian Average Rating")
        plt.xlim(0, 5)
        plt.title(f"Top {len(top)} Genres by Bayesian Average (m={m})")
        for i, (genre, score) in enumerate(top):
            total = genre_data[genre]["total_ratings"]
            plt.text(score + 0.01, i, f"{score:.2f} ({total} ratings)", va="center")
        plt.tight_layout()
        plt.show()

    def chart_price_vs_rating(self, books: list[Book]):
        """Scatter plot showing if higher priced books have better ratings."""
        valid_books = [b for b in books 
                       if b.price_usd is not None 
                       and b.average_rating is not None 
                       and b.price_usd > 0]

        if not valid_books:
            print("No valid price + rating pairs to chart.")
            return

        x = np.array([b.price_usd for b in valid_books])
        y = np.array([b.average_rating for b in valid_books])

        plt.figure(figsize=(10, 6))
        plt.scatter(x, y, alpha=0.6, s=30)
        plt.xlabel("Price (USD)")
        plt.ylabel("Average Rating")
        plt.title("Price vs. Average Rating")

        if len(valid_books) >= 2:
            slope, intercept = np.polyfit(x, y, 1)
            xs = np.linspace(x.min(), x.max(), 200)
            plt.plot(xs, slope * xs + intercept, color="red", lw=2, 
                     label=f"Trendline (slope={slope:.3f})")
            r = float(np.corrcoef(x, y)[0, 1])
            plt.annotate(f"Pearson r = {r:.2f}", xy=(0.02, 0.95), xycoords="axes fraction",
                         fontsize=10, ha="left", va="top")
            plt.legend()

        plt.tight_layout()
        plt.show()

    def chart_books_by_year(self, books: list[Book]):
        """Line chart showing books released by year."""
        year_counts = {}
        for book in books:
            if book.publication_year is None:
                continue
            year = book.publication_year
            year_counts[year] = year_counts.get(year, 0) + 1

        if not year_counts:
            print("No publication year data available to chart.")
            return

        sorted_years = sorted(year_counts.items())
        years = [y for y, _ in sorted_years]
        counts = [c for _, c in sorted_years]

        plt.figure(figsize=(12, 6))
        plt.plot(years, counts, linewidth=1.5)
        plt.xlabel("Year")
        plt.ylabel("Number of Books")
        plt.title("Books Released by Year")
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

    def chart_availability(self, books: list[Book]):
        """Pie chart showing checked in vs available books."""
        available_count = sum(1 for b in books if b.available is True)
        checked_out_count = sum(1 for b in books if b.available is False)

        if available_count == 0 and checked_out_count == 0:
            print("No availability data to chart.")
            return

        labels = ["Available", "Checked Out"]
        sizes = [available_count, checked_out_count]
        colors = ["#4CAF50", "#F44336"]

        plt.figure(figsize=(8, 8))
        plt.pie(sizes, labels=labels, colors=colors, autopct="%1.1f%%",
                startangle=90, textprops={"fontsize": 12})
        plt.title("Checked In vs Available Books")
        plt.tight_layout()
        plt.show()