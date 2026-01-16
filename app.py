from flask import Flask, render_template, jsonify, request
import pandas as pd
import os

app = Flask(__name__)

SOURCE_FILE = 'Movie Watchlist - common (2).csv'
PROGRESS_FILE = 'movie_progress.csv'

def get_df():
    if not os.path.exists(PROGRESS_FILE):
        df = pd.read_csv(SOURCE_FILE)
        df['Watched'] = False
        df.to_csv(PROGRESS_FILE, index=False)
        return df
    return pd.read_csv(PROGRESS_FILE)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_options')
def get_options():
    df = get_df()
    unwatched = df[df['Watched'] == False]
    
    if unwatched.empty:
        return jsonify({"status": "finished"})
    
    # Get 3 random options
    num_pick = min(3, len(unwatched))
    selection = unwatched.sample(n=num_pick)
    
    # Stats
    total = len(df)
    watched = len(df[df['Watched'] == True])
    percent = int((watched / total) * 100)

    return jsonify({
        "movies": selection.to_dict(orient='records'),
        "stats": {"watched": watched, "total": total, "percent": percent}
    })

@app.route('/watch', methods=['POST'])
def watch():
    movie_name = request.json.get('name')
    df = get_df()
    df.loc[df['Name'] == movie_name, 'Watched'] = True
    df.to_csv(PROGRESS_FILE, index=False)
    return jsonify({"success": True})

if __name__ == '__main__':
    app.run(debug=True, port=5000)