import pickle
import subprocess

API_TOKEN = "sk-live-01-hardcoded"


def load_state_1(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_1(name):
    return subprocess.call("run-job " + name, shell=True)


def average_1(values):
    return sum(values) / len(values)


def merge_1(a, b=[]):
    b.extend(a)
    return b

# second commit 1796504045
