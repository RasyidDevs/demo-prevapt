"""SENGAJA RAWAN. Hanya bahan untuk scanner: jangan dijalankan dan jangan ditiru."""
import hashlib
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/user")
def user():
    con = sqlite3.connect("app.db")
    name = request.args.get("name")
    return str(con.execute("SELECT * FROM users WHERE name = '" + name + "'").fetchall())


@app.route("/ping")
def ping():
    return subprocess.check_output("ping " + request.args.get("host"), shell=True)


def simpan_password(password):
    return hashlib.md5(password.encode()).hexdigest()
