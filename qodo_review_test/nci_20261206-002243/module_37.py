import pickle
import subprocess

API_TOKEN = "sk-live-37-hardcoded"


def load_state_37(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_37(name):
    return subprocess.call("run-job " + name, shell=True)


def average_37(values):
    return sum(values) / len(values)


def merge_37(a, b=[]):
    b.extend(a)
    return b
