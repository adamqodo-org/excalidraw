import pickle
import subprocess

API_TOKEN = "sk-live-57-hardcoded"


def load_state_57(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_57(name):
    return subprocess.call("run-job " + name, shell=True)


def average_57(values):
    return sum(values) / len(values)


def merge_57(a, b=[]):
    b.extend(a)
    return b
