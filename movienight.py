import csv
import random
import time
import os
import sys

# -----------------------------
# File handling (safe & local)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "Movie Watchlist - common (1).csv")

# -----------------------------
# Utilities
# -----------------------------
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def normalize(text):
    return (
        text.strip()
        .lower()
        .replace(" ", "")
        .replace("_", "")
        .replace("(", "")
        .replace(")", "")
    )

# -----------------------------
# Load & parse CSV
# -----------------------------
def load_movies(path):
    movies = []

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        header_map = {normalize(h): h for h in reader.fieldnames}

        def get(row, *possible_names):
            for name in possible_names:
                key = normalize(name)
                if key in header_map:
                    return row[header_map[key]]
            return None

        for row in reader:
            try:
                title = get(row, "name", "title")
                ranking = get(row, "ranktop250", "rank")
                year = get(row, "year")
                director = get(row, "director")
                runtime = get(row, "runtimeminutes", "runtime")

                if not title or not ranking:
                    continue

                movies.append({
                    "title": title.strip(),
                    "year": year.strip() if year else "—",
                    "director": director.strip() if director else "—",
                    "runtime": runtime.strip() if runtime else "—",
                    "ranking": int(ranking)
                })

            except:
                continue

    return movies

# -----------------------------
# Fun terminal effects
# -----------------------------
def spinning_effect(movies, spins=28, delay=0.07):
    for _ in range(spins):
        m = random.choice(movies)
        print(f"🎞️  Scanning archive… {m['title'][:50]}", end="\r", flush=True)
        time.sleep(delay)

def weighted_triple_pick(movies):
    weights = [(251 - m["ranking"]) for m in movies]
    pool = random.choices(movies, weights=weights, k=12)
    return random.sample(pool, 3)

def display_movie(movie, idx):
    print(f"🎬 OPTION {idx}")
    print(f"   {movie['title']} ({movie['year']})")
    print(f"   Director : {movie['director']}")
    print(f"   Runtime  : {movie['runtime']} minutes")
    print(f"   Ranking  : #{movie['ranking']} / 250")
    print("")

# -----------------------------
# Main program
# -----------------------------
def main():
    clear()
    print("🍿 MOVIE NIGHT DECISION ENGINE 🍿\n")
    time.sleep(1)

    if not os.path.exists(CSV_PATH):
        print("❌ CSV file not found.")
        print(f"Expected at: {CSV_PATH}")
        sys.exit(1)

    movies = load_movies(CSV_PATH)

    if not movies:
        print("❌ No valid movies found in CSV.")
        sys.exit(1)

    print(f"📀 {len(movies)} films loaded")
    time.sleep(1)

    print("\n🎰 Shuffling cinema history...\n")
    spinning_effect(movies)

    clear()
    print("🧠 Curating tonight’s choices...\n")
    time.sleep(1.5)

    for i in range(3, 0, -1):
        print(f"⏳ Revealing in {i}...")
        time.sleep(1)
        clear()

    picks = weighted_triple_pick(movies)

    print("🎉 TONIGHT’S TRIPLE FEATURE 🎉")
    print("══════════════════════════════\n")

    for idx, movie in enumerate(picks, start=1):
        display_movie(movie, idx)
        time.sleep(0.4)

    print("🎟️  No analysis paralysis.")
    print("🍿 Pick one and commit.\n")

# -----------------------------
if __name__ == "__main__":
    main()
