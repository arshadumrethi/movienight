import pandas as pd
import random
import os
import time

# Configuration - Since the script is in the same folder, no path prefixes are needed
SOURCE_FILE = 'Movie Watchlist - common (2).csv'
PROGRESS_FILE = 'movie_progress.csv'

def clear_screen():
    # Clears the terminal for a clean cinematic look
    os.system('cls' if os.name == 'nt' else 'clear')

def load_data():
    # Check if we already have a progress file in this folder
    if not os.path.exists(PROGRESS_FILE):
        if not os.path.exists(SOURCE_FILE):
            print(f"❌ Error: '{SOURCE_FILE}' not found in this folder.")
            print("Make sure this script and the CSV are in the same 'movienight' directory.")
            exit()
        
        # Initialize progress file for the first time
        df = pd.read_csv(SOURCE_FILE)
        df['Watched'] = False
        df.to_csv(PROGRESS_FILE, index=False)
        return df
    
    return pd.read_csv(PROGRESS_FILE)

def save_data(df):
    df.to_csv(PROGRESS_FILE, index=False)

def print_header():
    print("=" * 50)
    print("🎬   MOVIENIGHT 2.0: THE ULTIMATE CHALLENGE   🎬")
    print("=" * 50)

def main():
    df = load_data()
    unwatched = df[df['Watched'] == False]

    clear_screen()
    print_header()

    if unwatched.empty:
        print("\n🏆 CONGRATULATIONS! 🏆")
        print("You've conquered the entire list. You are a true cinephile.")
        return

    # Randomly pick up to 3 options from the unwatched pool
    num_to_pick = min(3, len(unwatched))
    options = unwatched.sample(n=num_to_pick)

    print(f"Checking your watchlist... ({len(unwatched)} films remaining)")
    time.sleep(0.8)
    print("Behold! Your three contenders for tonight:\n")
    
    options_indices = []
    for i, (idx, row) in enumerate(options.iterrows(), 1):
        print(f" {i} > {row['Name'].upper()}")
        print(f"     🎥 {row['Director']} | 🗓️ {row['Year']} | ⏳ {row['Runtime (minutes)']}m")
        print("-" * 50)
        options_indices.append(idx)

    print("\n[R] Re-roll the dice")
    print("[Q] Exit to the lobby")
    print("\nDid you pick one? Enter 1, 2, or 3 to mark it as WATCHED:")

    user_input = input(">>> ").strip().lower()

    if user_input == 'q':
        print("\nSee you next time. Enjoy the show!")
    elif user_input == 'r':
        main()
    elif user_input in ['1', '2', '3']:
        try:
            choice_idx = int(user_input) - 1
            if choice_idx >= len(options_indices):
                raise IndexError
            
            selected_row_index = options_indices[choice_idx]
            movie_name = df.loc[selected_row_index, 'Name']
            
            # Update the status
            df.at[selected_row_index, 'Watched'] = True
            save_data(df)
            
            watched_count = len(df[df['Watched'] == True])
            total_count = len(df)
            
            print(f"\n✅ NICE! '{movie_name}' added to your 'Completed' hall of fame.")
            print(f"📊 Progress: {watched_count}/{total_count} movies watched.")
            input("\nPress Enter to finish...")
        except (ValueError, IndexError):
            print("Selection out of range. Try again!")
            time.sleep(1)
            main()
    else:
        print("Closing program...")

if __name__ == "__main__":
    main()