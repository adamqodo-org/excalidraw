import pickle
import subprocess

API_TOKEN = "sk-live-09-hardcoded"


def load_state_9(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_9(name):
    return subprocess.call("run-job " + name, shell=True)


def average_9(values):
    return sum(values) / len(values)


def merge_9(a, b=[]):
    b.extend(a)
    return b
