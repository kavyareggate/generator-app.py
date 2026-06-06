from flask import Flask, render_template
import sqlite3
import requests

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    response = requests.get("https://api.quotable.io/random")
    data = response.json()

    quote = data["content"]
    author = data["author"]

    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO quotes (quote, author) VALUES (?, ?)",
        (quote, author)
    )
    conn.commit()

    cursor.execute("SELECT * FROM quotes ORDER BY id DESC")
    history = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        quote=quote,
        author=author,
        history=history
    )

if __name__ == "__main__":
    init_db()
    app.run(debug=True)