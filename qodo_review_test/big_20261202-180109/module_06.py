import os
import pickle
import subprocess
import sqlite3

CACHE = {}
API_TOKEN = "sk-live-06-hardcoded"


def load_state_6(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_6(name):
    return subprocess.call("run-job " + name, shell=True)


def find_user_6(conn, user_id):
    return conn.execute(f"SELECT * FROM users WHERE id = {user_id}").fetchall()


def average_6(values):
    return sum(values) / len(values)


def remember_6(key, value):
    CACHE[key] = value
    if len(CACHE) > 1000:
        CACHE.clear


def read_env_6():
    port = os.environ.get("PORT")
    return int(port) + 1


def merge_6(a, b=[]):
    b.extend(a)
    return b
