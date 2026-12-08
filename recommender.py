"""
Simple Movie Recommendation System
----------------------------------
Recommends movies based on what the user likes.

How it works (content-based filtering):
  1. The user enters interests (genres) OR names a movie they like.
  2. Every movie in our small dataset has a set of genre tags.
  3. We compare the user's interests with each movie's tags using
     Jaccard similarity:   score = |common tags| / |all tags combined|
  4. Movies are ranked by score (ties are broken by rating) and the
     best matches are displayed.

Run:  python recommender.py
Needs: nothing to install (standard Python only)
"""

# ---------------------------------------------------------------
# DATASET: a small sample catalogue (ratings are approximate)
# ---------------------------------------------------------------
MOVIES = [
    {"title": "Inception", "year": 2010, "rating": 8.8,
     "tags": {"sci-fi", "action", "thriller", "mystery"}},
    {"title": "The Dark Knight", "year": 2008, "rating": 9.0,
     "tags": {"action", "crime", "thriller", "drama"}},
    {"title": "Interstellar", "year": 2014, "rating": 8.7,
     "tags": {"sci-fi", "adventure", "drama"}},
    {"title": "The Matrix", "year": 1999, "rating": 8.7,
     "tags": {"sci-fi", "action"}},
    {"title": "Toy Story", "year": 1995, "rating": 8.3,
     "tags": {"animation", "family", "comedy", "adventure"}},
    {"title": "Finding Nemo", "year": 2003, "rating": 8.2,
     "tags": {"animation", "family", "adventure", "comedy"}},
    {"title": "The Godfather", "year": 1972, "rating": 9.2,
     "tags": {"crime", "drama"}},
    {"title": "Pulp Fiction", "year": 1994, "rating": 8.9,
     "tags": {"crime", "drama", "thriller"}},
    {"title": "Titanic", "year": 1997, "rating": 7.9,
     "tags": {"romance", "drama"}},
    {"title": "The Notebook", "year": 2004, "rating": 7.8,
     "tags": {"romance", "drama"}},
    {"title": "The Hangover", "year": 2009, "rating": 7.7,
     "tags": {"comedy"}},
    {"title": "Superbad", "year": 2007, "rating": 7.6,
     "tags": {"comedy"}},
    {"title": "Harry Potter and the Sorcerer's Stone", "year": 2001, "rating": 7.6,
     "tags": {"fantasy", "adventure", "family"}},
    {"title": "The Lord of the Rings: The Fellowship of the Ring", "year": 2001,
     "rating": 8.9, "tags": {"fantasy", "adventure", "action"}},
    {"title": "The Conjuring", "year": 2013, "rating": 7.5,
     "tags": {"horror", "mystery", "thriller"}},
    {"title": "Get Out", "year": 2017, "rating": 7.8,
     "tags": {"horror", "mystery", "thriller"}},
    {"title": "Forrest Gump", "year": 1994, "rating": 8.8,
     "tags": {"drama", "romance", "comedy"}},
    {"title": "Gladiator", "year": 2000, "rating": 8.5,
     "tags": {"action", "drama", "adventure"}},
    {"title": "Spirited Away", "year": 2001, "rating": 8.6,
     "tags": {"animation", "fantasy", "family", "adventure"}},
    {"title": "Parasite", "year": 2019, "rating": 8.5,
     "tags": {"thriller", "drama", "comedy"}},
    {"title": "Whiplash", "year": 2014, "rating": 8.5,
     "tags": {"drama", "music"}},
    {"title": "Saving Private Ryan", "year": 1998, "rating": 8.6,
     "tags": {"war", "drama", "action"}},
    {"title": "Sherlock Holmes", "year": 2009, "rating": 7.6,
     "tags": {"mystery", "action", "adventure"}},
    {"title": "La La Land", "year": 2016, "rating": 8.0,
     "tags": {"romance", "music", "drama", "comedy"}},
]

# Words people might type -> the tag we actually use
ALIASES = {
    "scifi": "sci-fi", "sci fi": "sci-fi", "science fiction": "sci-fi",
    "funny": "comedy", "scary": "horror", "kids": "family",
    "cartoon": "animation", "cartoons": "animation", "love": "romance",
    "detective": "mystery", "musical": "music", "fighting": "action",
}

# All genres available, built automatically from the dataset
ALL_TAGS = sorted({tag for movie in MOVIES for tag in movie["tags"]})


# ---------------------------------------------------------------
# CORE LOGIC
# ---------------------------------------------------------------
def jaccard_similarity(set_a, set_b):
    """Similarity between two sets: 0.0 (nothing in common) to 1.0 (identical)."""
    if not set_a or not set_b:
        return 0.0
    return len(set_a & set_b) / len(set_a | set_b)


def recommend(interests, top_n=5, exclude_title=None):
    """Score every movie against the interests and return the best ones."""
    results = []
    for movie in MOVIES:
        if movie["title"] == exclude_title:
            continue  # don't recommend the movie the user already named

        score = jaccard_similarity(interests, movie["tags"])
        if score > 0:  # keep only movies that share at least one tag
            results.append((score, movie))

    # Highest similarity first; if tied, higher rating first
    results.sort(key=lambda item: (item[0], item[1]["rating"]), reverse=True)
    return results[:top_n]


def parse_interests(text):
    """Turn 'Sci-Fi, funny, xyz' into ({'sci-fi', 'comedy'}, ['xyz'])."""
    valid, unknown = set(), []
    for part in text.lower().split(","):
        word = part.strip()
        if not word:
            continue
        word = ALIASES.get(word, word)
        if word in ALL_TAGS:
            valid.add(word)
        else:
            unknown.append(word)
    return valid, unknown


def find_movie(text):
    """Find a movie by (part of) its title, ignoring upper/lower case."""
    text = text.lower().strip()
    if not text:
        return None
    for movie in MOVIES:  # exact match first
        if movie["title"].lower() == text:
            return movie
    for movie in MOVIES:  # then partial match
        if text in movie["title"].lower():
            return movie
    return None


# ---------------------------------------------------------------
# DISPLAY
# ---------------------------------------------------------------
def show_recommendations(results, interests):
    if not results:
        print("\nSorry, no movies matched those interests. Try different ones.")
        return

    print("\nTop recommendations for you:")
    print("-" * 55)
    for rank, (score, movie) in enumerate(results, start=1):
        matched = ", ".join(sorted(interests & movie["tags"]))
        print(f"{rank}. {movie['title']} ({movie['year']})  -  rating {movie['rating']}")
        print(f"   Match: {score:.0%}  |  Matching genres: {matched}")
    print("-" * 55)


# ---------------------------------------------------------------
# USER INTERACTION
# ---------------------------------------------------------------
def mode_by_interests():
    print("\nAvailable genres:", ", ".join(ALL_TAGS))
    text = input("Enter your interests separated by commas (e.g. sci-fi, action): ")
    interests, unknown = parse_interests(text)

    if unknown:
        print(f"(Ignored unknown genres: {', '.join(unknown)})")
    if not interests:
        print("No valid genres entered. Please try again.")
        return

    show_recommendations(recommend(interests), interests)


def mode_by_movie():
    text = input("Name a movie you like: ")
    movie = find_movie(text)

    if movie is None:
        print("Sorry, that movie isn't in my list. Try another one.")
        return

    print(f"\nYou picked: {movie['title']} (genres: {', '.join(sorted(movie['tags']))})")
    show_recommendations(
        recommend(movie["tags"], exclude_title=movie["title"]), movie["tags"]
    )


def main():
    print("=" * 55)
    print("   Movie Recommendation System")
    print("=" * 55)

    # Continuous loop: keeps running until the user chooses to quit
    while True:
        print("\nWhat would you like to do?")
        print("  1. Get recommendations from my interests")
        print("  2. Find movies similar to one I like")
        print("  3. Quit")
        choice = input("Enter 1, 2 or 3: ").strip()

        if choice == "1":
            mode_by_interests()
        elif choice == "2":
            mode_by_movie()
        elif choice == "3" or choice.lower() in ("q", "quit", "exit"):
            print("Thanks for using the recommender. Enjoy your movie!")
            break
        else:
            print("Invalid choice. Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()