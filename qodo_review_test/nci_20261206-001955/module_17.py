import pickle
import subprocess

API_TOKEN = "sk-live-17-hardcoded"


def load_state_17(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_17(name):
    return subprocess.call("run-job " + name, shell=True)


def average_17(values):
    return sum(values) / len(values)


def merge_17(a, b=[]):
    b.extend(a)
    return b
