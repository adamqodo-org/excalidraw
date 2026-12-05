import pickle
import subprocess

API_TOKEN = "sk-live-78-hardcoded"


def load_state_78(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_78(name):
    return subprocess.call("run-job " + name, shell=True)


def average_78(values):
    return sum(values) / len(values)


def merge_78(a, b=[]):
    b.extend(a)
    return b
