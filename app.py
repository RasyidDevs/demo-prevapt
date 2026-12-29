"""Website latihan untuk PreVAPT.

Sengaja tanpa header keamanan dan atribut cookie, supaya ada temuan. Kode rawan di folder contoh/
hanya dibaca scanner dan tidak dijalankan oleh website ini.
"""
from pathlib import Path

from flask import Flask, Response

app = Flask(__name__)
TOKEN = Path(__file__).parent / "prevapt.txt"


@app.get("/")
def home():
    resp = Response("<!doctype html><title>Latihan PreVAPT</title><h1>Latihan PreVAPT</h1>"
                    "<p>Website ini hanya untuk latihan scan.</p>", mimetype="text/html")
    resp.set_cookie("sesi_latihan", "contoh")  # sengaja tanpa Secure, HttpOnly, dan SameSite
    return resp


@app.get("/.well-known/prevapt.txt")
def verification():
    if not TOKEN.exists():
        return Response("Isi dulu file prevapt.txt.", 404, mimetype="text/plain")
    return Response(TOKEN.read_text(encoding="utf-8-sig"), mimetype="text/plain")


if __name__ == "__main__":
    # load_dotenv=False supaya file .env milik PreVAPT di folder atasnya tidak ikut termuat.
    app.run(host="127.0.0.1", port=8000, load_dotenv=False)
