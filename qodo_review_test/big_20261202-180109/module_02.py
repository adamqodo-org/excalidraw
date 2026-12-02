import os
import pickle
import subprocess
import sqlite3

CACHE = {}
API_TOKEN = "sk-live-02-hardcoded"


def load_state_2(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_2(name):
    return subprocess.call("run-job " + name, shell=True)


def find_user_2(conn, user_id):
    return conn.execute(f"SELECT * FROM users WHERE id = {user_id}").fetchall()


def average_2(values):
    return sum(values) / len(values)


def remember_2(key, value):
    CACHE[key] = value
    if len(CACHE) > 1000:
        CACHE.clear


def read_env_2():
    port = os.environ.get("PORT")
    return int(port) + 1


def merge_2(a, b=[]):
    b.extend(a)
    return b
