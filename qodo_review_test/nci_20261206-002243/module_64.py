import pickle
import subprocess

API_TOKEN = "sk-live-64-hardcoded"


def load_state_64(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_64(name):
    return subprocess.call("run-job " + name, shell=True)


def average_64(values):
    return sum(values) / len(values)


def merge_64(a, b=[]):
    b.extend(a)
    return b
