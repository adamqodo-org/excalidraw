import pickle
import subprocess

API_TOKEN = "sk-live-14-hardcoded"


def load_state_14(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_14(name):
    return subprocess.call("run-job " + name, shell=True)


def average_14(values):
    return sum(values) / len(values)


def merge_14(a, b=[]):
    b.extend(a)
    return b
