# Movie Recommendation System

A simple content-based recommendation system built in Python as part of my AI internship at **DecodeLabs**. It recommends movies based on a user's interests or a movie they already like.

## Goal

Create a simple recommendation system based on user preferences:
- Take user input (choices or interests)
- Match preferences using logic or similarity
- Display recommended items

## Features

- **Two ways to get recommendations:**
  1. Enter your favourite genres (for example `sci-fi, action`)
  2. Name a movie you like and get similar ones
- Understands everyday words (`funny` → comedy, `scary` → horror, `scifi` → sci-fi)
- Ignores unknown genres and tells the user
- Shows a match percentage and the matching genres for each recommendation
- Runs in a loop until the user chooses to quit
- Uses only standard Python, so there is nothing to install

## How It Works

This is **content-based filtering**:

1. Every movie in the dataset (24 sample movies) has a set of genre tags.
2. The user's interests are turned into a set of tags too.
3. Each movie is scored with **Jaccard similarity**:

   ```
   score = (tags in common) / (all different tags combined)
   ```

   For example, if you like `sci-fi, action` and a movie is tagged `sci-fi, action`, the score is 100%. If a movie has 4 tags and shares 2 with you, the score is lower (2 shared out of 4 total = 50%).
4. Movies are ranked by score. Ties are broken by rating.
5. The top 5 are displayed.

Because movies with fewer tags can score higher on a single genre, results favour focused movies over ones with many tags. This is a known property of Jaccard similarity.

## Requirements

- Python 3.6 or higher
- No external libraries

## How to Run

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
cd YOUR-REPO-NAME
python recommender.py
```

On some systems, use `python3 recommender.py` instead.

## Sample Run

```
What would you like to do?
  1. Get recommendations from my interests
  2. Find movies similar to one I like
  3. Quit
Enter 1, 2 or 3: 2
Name a movie you like: inception

You picked: Inception (genres: action, mystery, sci-fi, thriller)

Top recommendations for you:
-------------------------------------------------------
1. The Matrix (1999)  -  rating 8.7
   Match: 50%  |  Matching genres: action, sci-fi
2. Get Out (2017)  -  rating 7.8
   Match: 40%  |  Matching genres: mystery, thriller
3. Sherlock Holmes (2009)  -  rating 7.6
   Match: 40%  |  Matching genres: action, mystery
4. The Conjuring (2013)  -  rating 7.5
   Match: 40%  |  Matching genres: mystery, thriller
5. The Dark Knight (2008)  -  rating 9.0
   Match: 33%  |  Matching genres: action, thriller
-------------------------------------------------------
```

## Project Structure

```
├── recommender.py   # the full recommendation system
└── README.md
```

## Skills Practiced

- Logic building (loops, conditions, input validation)
- Pattern matching with sets and similarity scoring
- Core recommendation concepts (content-based filtering)
- Writing clean, reusable functions

## Limitations and Future Improvements

- The dataset is small and ratings are approximate sample values.
- Only genre tags are used. Adding directors, actors or keywords would improve matches.
- Add a rating filter or release-year filter.
- Load movies from a CSV file instead of a hard-coded list.
- Try TF-IDF with cosine similarity, or collaborative filtering using multiple users' ratings.

## Author

Sarah Moazzam
AI Intern at DecodeLabs
[LinkedIn](www.linkedin.com/in/sarah-moazzam-04a953406) · [GitHub](https://github.com/Sarahcodes22)
