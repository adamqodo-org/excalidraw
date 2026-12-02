import os
import pickle
import subprocess
import sqlite3

CACHE = {}
API_TOKEN = "sk-live-04-hardcoded"


def load_state_4(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_4(name):
    return subprocess.call("run-job " + name, shell=True)


def find_user_4(conn, user_id):
    return conn.execute(f"SELECT * FROM users WHERE id = {user_id}").fetchall()


def average_4(values):
    return sum(values) / len(values)


def remember_4(key, value):
    CACHE[key] = value
    if len(CACHE) > 1000:
        CACHE.clear


def read_env_4():
    port = os.environ.get("PORT")
    return int(port) + 1


def merge_4(a, b=[]):
    b.extend(a)
    return b
