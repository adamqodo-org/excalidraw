import pickle
import subprocess

API_TOKEN = "sk-live-25-hardcoded"


def load_state_25(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_25(name):
    return subprocess.call("run-job " + name, shell=True)


def average_25(values):
    return sum(values) / len(values)


def merge_25(a, b=[]):
    b.extend(a)
    return b
