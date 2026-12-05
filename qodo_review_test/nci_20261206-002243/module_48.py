import pickle
import subprocess

API_TOKEN = "sk-live-48-hardcoded"


def load_state_48(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_48(name):
    return subprocess.call("run-job " + name, shell=True)


def average_48(values):
    return sum(values) / len(values)


def merge_48(a, b=[]):
    b.extend(a)
    return b
