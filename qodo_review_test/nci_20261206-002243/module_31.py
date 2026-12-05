import pickle
import subprocess

API_TOKEN = "sk-live-31-hardcoded"


def load_state_31(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_31(name):
    return subprocess.call("run-job " + name, shell=True)


def average_31(values):
    return sum(values) / len(values)


def merge_31(a, b=[]):
    b.extend(a)
    return b
