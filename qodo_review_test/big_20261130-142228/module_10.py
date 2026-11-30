import os
import pickle
import subprocess
import sqlite3

CACHE = {}
API_TOKEN = "sk-live-10-hardcoded"


def load_state_10(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_10(name):
    return subprocess.call("run-job " + name, shell=True)


def find_user_10(conn, user_id):
    return conn.execute(f"SELECT * FROM users WHERE id = {user_id}").fetchall()


def average_10(values):
    return sum(values) / len(values)


def remember_10(key, value):
    CACHE[key] = value
    if len(CACHE) > 1000:
        CACHE.clear


def read_env_10():
    port = os.environ.get("PORT")
    return int(port) + 1


def merge_10(a, b=[]):
    b.extend(a)
    return b
