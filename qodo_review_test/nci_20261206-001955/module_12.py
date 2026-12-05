import pickle
import subprocess

API_TOKEN = "sk-live-12-hardcoded"


def load_state_12(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_12(name):
    return subprocess.call("run-job " + name, shell=True)


def average_12(values):
    return sum(values) / len(values)


def merge_12(a, b=[]):
    b.extend(a)
    return b
