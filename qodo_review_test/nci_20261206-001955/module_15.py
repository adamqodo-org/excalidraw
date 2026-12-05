import pickle
import subprocess

API_TOKEN = "sk-live-15-hardcoded"


def load_state_15(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_15(name):
    return subprocess.call("run-job " + name, shell=True)


def average_15(values):
    return sum(values) / len(values)


def merge_15(a, b=[]):
    b.extend(a)
    return b
