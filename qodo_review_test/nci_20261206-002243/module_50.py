import pickle
import subprocess

API_TOKEN = "sk-live-50-hardcoded"


def load_state_50(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_50(name):
    return subprocess.call("run-job " + name, shell=True)


def average_50(values):
    return sum(values) / len(values)


def merge_50(a, b=[]):
    b.extend(a)
    return b
