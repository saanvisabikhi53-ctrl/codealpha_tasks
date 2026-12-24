
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import secrets
from urllib.parse import urlsplit

app = Flask(__name__)

DATABASE = "urls.db"


# Create database and table
def init_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            original_url TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route('/')
def home():
    conn = sqlite3.connect(DATABASE)

    urls = conn.execute(
        "SELECT original_url, short_code FROM urls ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template('index.html', urls=urls)


# Shorten URL
@app.route('/shorten', methods=['POST'])
def shorten_url():

    original_url = request.form.get('original_url', '').strip()

    parsed_url = urlsplit(original_url)

    if parsed_url.scheme not in ('http', 'https') or not parsed_url.netloc:
        return render_template(
            'index.html',
            error="Please enter a valid HTTP or HTTPS URL."
        )

    conn = sqlite3.connect(DATABASE)

    # Generate unique short code
    while True:
        short_code = secrets.token_urlsafe(5)

        existing = conn.execute(
            "SELECT id FROM urls WHERE short_code = ?",
            (short_code,)
        ).fetchone()

        if not existing:
            break

    # Save URL in database
    conn.execute(
        "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
        (short_code, original_url)
    )

    conn.commit()

    urls = conn.execute(
    "SELECT original_url, short_code FROM urls ORDER BY id DESC"
    ).fetchall()

    conn.close()

    short_url = url_for(
        'redirect_to_url',
        code=short_code,
        _external=True
    )

    return render_template(
    'index.html',
    short_url=short_url,
    urls=urls
)


# Redirect to original URL
@app.route('/<code>')
def redirect_to_url(code):

    conn = sqlite3.connect(DATABASE)

    result = conn.execute(
        "SELECT original_url FROM urls WHERE short_code = ?",
        (code,)
    ).fetchone()

    conn.close()

    if result:
        return redirect(result[0])

    return "Short URL not found!", 404


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
