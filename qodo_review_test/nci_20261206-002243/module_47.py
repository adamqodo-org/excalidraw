import pickle
import subprocess

API_TOKEN = "sk-live-47-hardcoded"


def load_state_47(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_47(name):
    return subprocess.call("run-job " + name, shell=True)


def average_47(values):
    return sum(values) / len(values)


def merge_47(a, b=[]):
    b.extend(a)
    return b
