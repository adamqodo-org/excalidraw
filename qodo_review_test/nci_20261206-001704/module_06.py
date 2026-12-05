import pickle
import subprocess

API_TOKEN = "sk-live-06-hardcoded"


def load_state_6(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_6(name):
    return subprocess.call("run-job " + name, shell=True)


def average_6(values):
    return sum(values) / len(values)


def merge_6(a, b=[]):
    b.extend(a)
    return b
