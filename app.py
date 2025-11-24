
from flask import Flask, render_template, request, redirect
import sqlite3, string, random

app = Flask(__name__)
DB = "data.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS urls (id INTEGER PRIMARY KEY, code TEXT, url TEXT)")
    conn.commit()
    conn.close()

def generate_code(length=6):
    import random, string
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        original = request.form["url"]
        code = generate_code()
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("INSERT INTO urls (code, url) VALUES (?,?)", (code, original))
        conn.commit()
        conn.close()
        return render_template("index.html", short=code)
    return render_template("index.html")

@app.route("/<code>")
def go(code):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT url FROM urls WHERE code=?", (code,))
    row = c.fetchone()
    conn.close()
    if row:
        return redirect(row[0])
    return "URL not found", 404

if __name__ == "__main__":
    init_db()
    app.run()
