import pickle
import subprocess

API_TOKEN = "sk-live-07-hardcoded"


def load_state_7(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_7(name):
    return subprocess.call("run-job " + name, shell=True)


def average_7(values):
    return sum(values) / len(values)


def merge_7(a, b=[]):
    b.extend(a)
    return b
