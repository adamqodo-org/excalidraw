import pickle
import subprocess

API_TOKEN = "sk-live-58-hardcoded"


def load_state_58(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_58(name):
    return subprocess.call("run-job " + name, shell=True)


def average_58(values):
    return sum(values) / len(values)


def merge_58(a, b=[]):
    b.extend(a)
    return b
