import pickle
import subprocess

API_TOKEN = "sk-live-39-hardcoded"


def load_state_39(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_39(name):
    return subprocess.call("run-job " + name, shell=True)


def average_39(values):
    return sum(values) / len(values)


def merge_39(a, b=[]):
    b.extend(a)
    return b
