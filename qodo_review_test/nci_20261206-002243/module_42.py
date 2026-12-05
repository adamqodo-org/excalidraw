import pickle
import subprocess

API_TOKEN = "sk-live-42-hardcoded"


def load_state_42(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_42(name):
    return subprocess.call("run-job " + name, shell=True)


def average_42(values):
    return sum(values) / len(values)


def merge_42(a, b=[]):
    b.extend(a)
    return b
