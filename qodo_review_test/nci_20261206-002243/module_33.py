import pickle
import subprocess

API_TOKEN = "sk-live-33-hardcoded"


def load_state_33(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_33(name):
    return subprocess.call("run-job " + name, shell=True)


def average_33(values):
    return sum(values) / len(values)


def merge_33(a, b=[]):
    b.extend(a)
    return b
