import pickle
import subprocess

API_TOKEN = "sk-live-44-hardcoded"


def load_state_44(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_44(name):
    return subprocess.call("run-job " + name, shell=True)


def average_44(values):
    return sum(values) / len(values)


def merge_44(a, b=[]):
    b.extend(a)
    return b
