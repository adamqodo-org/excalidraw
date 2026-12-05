import pickle
import subprocess

API_TOKEN = "sk-live-45-hardcoded"


def load_state_45(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_45(name):
    return subprocess.call("run-job " + name, shell=True)


def average_45(values):
    return sum(values) / len(values)


def merge_45(a, b=[]):
    b.extend(a)
    return b
