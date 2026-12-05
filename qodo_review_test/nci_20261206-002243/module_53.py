import pickle
import subprocess

API_TOKEN = "sk-live-53-hardcoded"


def load_state_53(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_53(name):
    return subprocess.call("run-job " + name, shell=True)


def average_53(values):
    return sum(values) / len(values)


def merge_53(a, b=[]):
    b.extend(a)
    return b
