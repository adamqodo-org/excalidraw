import pickle
import subprocess

API_TOKEN = "sk-live-30-hardcoded"


def load_state_30(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_30(name):
    return subprocess.call("run-job " + name, shell=True)


def average_30(values):
    return sum(values) / len(values)


def merge_30(a, b=[]):
    b.extend(a)
    return b
