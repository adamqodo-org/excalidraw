import pickle
import subprocess

API_TOKEN = "sk-live-49-hardcoded"


def load_state_49(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_49(name):
    return subprocess.call("run-job " + name, shell=True)


def average_49(values):
    return sum(values) / len(values)


def merge_49(a, b=[]):
    b.extend(a)
    return b
