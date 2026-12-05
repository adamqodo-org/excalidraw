import pickle
import subprocess

API_TOKEN = "sk-live-36-hardcoded"


def load_state_36(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_36(name):
    return subprocess.call("run-job " + name, shell=True)


def average_36(values):
    return sum(values) / len(values)


def merge_36(a, b=[]):
    b.extend(a)
    return b
