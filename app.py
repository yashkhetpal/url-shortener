from flask import Flask, request , jsonify,redirect
import random, string
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect("links.db")
conn.execute("create table if not exists links( code primary key , long_url text)")
conn.commit()
conn.close() 

@app.route("/")
def home():
    return """
    <h1>Yash's URL Shortener</h1>
    <form action="/shorten">
        <input name="url" placeholder="paste a long url here" size="50">
        <button>Shorten it</button>
    </form>
    """

@app.route("/shorten")
def shorten_door():
    long_url = request.args.get("url")          # ← danger born here (might be None)

    if long_url is None:                         # ← guard: catch it immediately
        return "error: you must provide a url, like /shorten?url=https://youtube.com"
    code = "".join(random.choices(string.ascii_letters + string.digits, k=5))
    conn = sqlite3.connect("links.db")
    conn.execute("insert into links (code, long_url) values (? , ?)",(code , long_url))
    conn.commit()
    rows = conn.execute("select * from links").fetchall()
    print(rows)
    conn.close()

    short = "http://localhost:5000/" + code
    return ("<h1>Done!</h1><p>your short link: <a href='" + short + "'>"
            + short + "</a></p>")


@app.route("/<code>")
def go(code):
   conn = sqlite3.connect("links.db")
   row = conn.execute("select long_url from links where code = ?",(code,)).fetchone()
   conn.close()
   if row is None:
       return "error no such code"
   return redirect(row[0])

 

if __name__ == "__main__":
    app.run(debug=True)
