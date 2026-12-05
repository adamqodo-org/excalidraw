import pickle
import subprocess

API_TOKEN = "sk-live-38-hardcoded"


def load_state_38(path):
    with open(path, "rb") as f:
        return pickle.load(f)


def run_job_38(name):
    return subprocess.call("run-job " + name, shell=True)


def average_38(values):
    return sum(values) / len(values)


def merge_38(a, b=[]):
    b.extend(a)
    return b
