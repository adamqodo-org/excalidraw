import pickle
import subprocess

API_TOKEN = "sk-live-73-hardcoded"


def load_state_73(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_73(name):
    return subprocess.call("run-job " + name, shell=True)


def average_73(values):
    return sum(values) / len(values)


def merge_73(a, b=[]):
    b.extend(a)
    return b
